// StayGenie-AI Frontend JavaScript

// Global state
const state = {
    hotelUniverse: null,
    currentPersona: null,
    lastDebate: null,
    conversationHistory: []
};

// API base URL
const API_BASE = '/api';

// DOM elements
const elements = {
    generateHotelsBtn: document.getElementById('generateHotelsBtn'),
    resetBtn: document.getElementById('resetBtn'),
    searchBtn: document.getElementById('searchBtn'),
    userQuery: document.getElementById('userQuery'),
    loadingState: document.getElementById('loadingState'),
    resultsArea: document.getElementById('resultsArea'),
    emptyState: document.getElementById('emptyState'),
    personaDisplay: document.getElementById('personaDisplay'),
    routingDisplay: document.getElementById('routingDisplay'),
    hotelStats: document.getElementById('hotelStats'),
    recommendedHotels: document.getElementById('recommendedHotels'),
    itineraryModal: document.getElementById('itineraryModal'),
    itineraryContent: document.getElementById('itineraryContent')
};

// Event listeners
document.addEventListener('DOMContentLoaded', () => {
    initializeApp();
    attachEventListeners();
});

function initializeApp() {
    console.log('🚀 Initializing StayGenie-AI...');
    loadHotelUniverse();
    loadPersona();
}

function attachEventListeners() {
    elements.generateHotelsBtn.addEventListener('click', generateHotels);
    elements.resetBtn.addEventListener('click', resetSession);
    elements.searchBtn.addEventListener('click', performSearch);
    elements.userQuery.addEventListener('keypress', (e) => {
        if (e.key === 'Enter' && e.ctrlKey) {
            performSearch();
        }
    });

    // Tab switching
    document.querySelectorAll('.tab-btn').forEach(btn => {
        btn.addEventListener('click', () => switchTab(btn));
    });

    // Example query chips
    document.querySelectorAll('.query-chip').forEach(chip => {
        chip.addEventListener('click', () => {
            elements.userQuery.value = chip.dataset.query;
            performSearch();
        });
    });

    // Modal close
    document.querySelector('.modal-close')?.addEventListener('click', closeModal);
    elements.itineraryModal?.addEventListener('click', (e) => {
        if (e.target === elements.itineraryModal) {
            closeModal();
        }
    });
}

// API Functions
async function loadHotelUniverse() {
    try {
        const response = await fetch(`${API_BASE}/hotels`);
        const data = await response.json();

        if (data.success && data.data?.hotels?.length > 0) {
            state.hotelUniverse = data.data;
            updateHotelStats(data.data);
            console.log(`✅ Loaded ${data.data.hotels.length} hotels`);
        } else {
            elements.hotelStats.innerHTML = '<p class="text-muted">No hotels generated yet. Click "Generate Hotels" to start.</p>';
        }
    } catch (error) {
        console.error('Error loading hotels:', error);
        showNotification('Failed to load hotels', 'error');
    }
}

async function generateHotels() {
    elements.generateHotelsBtn.disabled = true;
    elements.generateHotelsBtn.textContent = 'Generating...';

    try {
        const response = await fetch(`${API_BASE}/hotels/generate`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({
                hints: 'Create diverse hotels across Florida cities with various price ranges and archetypes'
            })
        });

        const data = await response.json();

        if (data.success) {
            state.hotelUniverse = data.data;
            updateHotelStats(data.data);
            showNotification(data.message, 'success');
            console.log('✅ Hotels generated successfully');
        } else {
            throw new Error(data.error || 'Failed to generate hotels');
        }
    } catch (error) {
        console.error('Error generating hotels:', error);
        showNotification('Failed to generate hotels: ' + error.message, 'error');
    } finally {
        elements.generateHotelsBtn.disabled = false;
        elements.generateHotelsBtn.textContent = 'Generate Hotels';
    }
}

async function loadPersona() {
    try {
        const response = await fetch(`${API_BASE}/persona`);
        const data = await response.json();

        if (data.success && data.data) {
            state.currentPersona = data.data;
            updatePersonaDisplay(data.data);
        }
    } catch (error) {
        console.error('Error loading persona:', error);
    }
}

async function performSearch() {
    const query = elements.userQuery.value.trim();

    if (!query) {
        showNotification('Please enter a search query', 'warning');
        return;
    }

    if (!state.hotelUniverse || state.hotelUniverse.hotels.length === 0) {
        showNotification('Please generate hotels first', 'warning');
        return;
    }

    // Show loading state
    elements.emptyState.style.display = 'none';
    elements.resultsArea.style.display = 'none';
    elements.loadingState.style.display = 'block';

    // Animate loading steps
    animateLoadingSteps();

    try {
        const response = await fetch(`${API_BASE}/recommend`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({
                query: query,
                profile: state.currentPersona || {}
            })
        });

        const data = await response.json();

        if (data.success) {
            state.lastDebate = data.data.recommendation;
            state.currentPersona = data.data.persona;

            // Update displays
            updatePersonaDisplay(data.data.persona);
            updateRoutingDisplay(data.data.routing);
            displayDebateResults(data.data.recommendation);

            // Show results
            elements.loadingState.style.display = 'none';
            elements.resultsArea.style.display = 'block';

            // Scroll to results
            elements.resultsArea.scrollIntoView({ behavior: 'smooth', block: 'start' });
        } else {
            throw new Error(data.error || 'Search failed');
        }
    } catch (error) {
        console.error('Search error:', error);
        showNotification('Search failed: ' + error.message, 'error');
        elements.loadingState.style.display = 'none';
        elements.emptyState.style.display = 'block';
    }
}

async function resetSession() {
    if (!confirm('Reset your session? This will clear your conversation history and persona.')) {
        return;
    }

    try {
        const response = await fetch(`${API_BASE}/reset`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' }
        });

        const data = await response.json();

        if (data.success) {
            state.currentPersona = null;
            state.lastDebate = null;
            state.conversationHistory = [];

            elements.personaDisplay.innerHTML = '<p class="text-muted">Start a conversation to build your persona...</p>';
            elements.routingDisplay.innerHTML = '<p class="text-muted">Processing mode will appear here...</p>';
            elements.resultsArea.style.display = 'none';
            elements.emptyState.style.display = 'block';
            elements.userQuery.value = '';

            showNotification('Session reset successfully', 'success');
        }
    } catch (error) {
        console.error('Reset error:', error);
        showNotification('Failed to reset session', 'error');
    }
}

async function generateItinerary(hotelId) {
    try {
        // Show modal with loading state
        elements.itineraryContent.innerHTML = `
            <div style="text-align: center; padding: 3rem;">
                <div class="loading-spinner" style="margin: 0 auto 1.5rem auto;"></div>
                <p class="loading-text">AI is planning your perfect trip...</p>
                <p class="text-muted" style="font-size: 0.875rem;">Generating day-by-day itinerary, finding nearby attractions, and curating restaurant recommendations</p>
            </div>
        `;
        openModal();

        const response = await fetch(`${API_BASE}/itinerary`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({
                hotel_id: hotelId,
                days: 3,
                trip_info: {
                    group_size: 2,
                    dates: 'Flexible'
                }
            })
        });

        const data = await response.json();

        if (data.success) {
            displayItinerary(data.data);
        } else {
            throw new Error(data.error || 'Failed to generate itinerary');
        }
    } catch (error) {
        console.error('Itinerary error:', error);
        closeModal();
        showNotification('Failed to generate itinerary: ' + error.message, 'error');
    }
}

// Display Functions
function updateHotelStats(hotelData) {
    const hotelCount = hotelData.hotels?.length || 0;
    const archetypeCount = hotelData.archetypes?.length || 0;

    const priceRange = hotelData.hotels?.length > 0
        ? {
            min: Math.min(...hotelData.hotels.map(h => h.base_nightly_price)),
            max: Math.max(...hotelData.hotels.map(h => h.base_nightly_price))
        }
        : { min: 0, max: 0 };

    elements.hotelStats.innerHTML = `
        <div class="stats-grid">
            <p><strong>🏨 Hotels:</strong> ${hotelCount}</p>
            <p><strong>🎯 Archetypes:</strong> ${archetypeCount}</p>
            <p><strong>💰 Price Range:</strong> $${priceRange.min}-$${priceRange.max}/night</p>
            <p><strong>📍 Cities:</strong> ${new Set(hotelData.hotels.map(h => h.city)).size}</p>
        </div>
    `;
}

function updatePersonaDisplay(persona) {
    if (!persona) {
        elements.personaDisplay.innerHTML = '<p class="text-muted">Start a conversation to build your persona...</p>';
        return;
    }

    const hotelPrefs = persona.hotel_preferences || {};

    elements.personaDisplay.innerHTML = `
        <div class="persona-details">
            <p><strong>🎯 Trip Purpose:</strong> ${persona.inferred_trip_purpose || 'Unknown'}</p>
            <p><strong>💵 Budget:</strong> ${persona.budget_sensitivity || 'Medium'}</p>
            <p><strong>✈️ Travel Style:</strong> ${persona.preferred_travel_style?.join(', ') || 'Not specified'}</p>
            <p><strong>🔊 Noise:</strong> ${hotelPrefs.noise_tolerance || 'Medium'} tolerance</p>
            <p><strong>🎁 Priorities:</strong> ${hotelPrefs.amenity_priorities?.slice(0, 3).join(', ') || 'None yet'}</p>
            ${persona.accessibility_needs?.length > 0 ? `<p><strong>♿ Accessibility:</strong> ${persona.accessibility_needs.join(', ')}</p>` : ''}
            <p class="text-muted mt-10"><em>${persona.evolution_explanation || ''}</em></p>
        </div>
    `;
}

function updateRoutingDisplay(routing) {
    if (!routing) return;

    const modeIcons = {
        'debate_mode': '🎭',
        'quick_answer': '⚡',
        'persona_update': '👤',
        'itinerary_generation': '🗓️',
        'comparison_mode': '⚖️'
    };

    const icon = modeIcons[routing.primary_mode] || '🤖';
    const mode = routing.primary_mode?.replace(/_/g, ' ').replace(/\b\w/g, l => l.toUpperCase()) || 'Unknown';

    elements.routingDisplay.innerHTML = `
        <div class="routing-details">
            <p><strong>${icon} Mode:</strong> ${mode}</p>
            <p><strong>📊 Confidence:</strong> ${Math.round(routing.confidence * 100)}%</p>
            <p><strong>🎯 Complexity:</strong> ${routing.query_complexity || 'Medium'}</p>
            <p class="text-muted mt-10"><em>${routing.reasoning || ''}</em></p>
            <div class="mt-10">
                <p class="text-muted">Active Subsystems:</p>
                <p>• Debate: ${routing.enable_debate ? '✅' : '❌'}</p>
                <p>• Persona: ${routing.enable_persona_evolution ? '✅' : '❌'}</p>
                <p>• Trip Composer: ${routing.enable_trip_composer ? '✅' : '❌'}</p>
            </div>
        </div>
    `;
}

function displayDebateResults(debate) {
    // Update tab contents
    document.querySelector('#mediator-content .debate-view').textContent = debate.mediator_view || '';
    document.querySelector('#advocate-content .debate-view').textContent = debate.advocate_view || '';
    document.querySelector('#skeptic-content .debate-view').textContent = debate.skeptic_view || '';
    document.querySelector('#critic-content .debate-view').textContent = debate.critic_view || '';

    // Extract recommended hotels from mediator view
    displayRecommendedHotels();
}

function displayRecommendedHotels() {
    if (!state.hotelUniverse || !state.hotelUniverse.hotels) return;

    let recommendedHotels = [];

    // Try to extract hotel IDs/names from mediator's recommendation
    if (state.lastDebate && state.lastDebate.mediator_view) {
        const mediatorText = state.lastDebate.mediator_view;

        // Method 1: Look for structured format **RECOMMENDED HOTELS: [hotel_001, hotel_002, hotel_003]**
        const structuredMatch = mediatorText.match(/\*\*RECOMMENDED HOTELS:\s*\[(.*?)\]\*\*/i);
        if (structuredMatch) {
            const hotelIds = structuredMatch[1].split(',').map(id => id.trim());
            console.log('Found structured hotel IDs:', hotelIds);

            hotelIds.forEach(hotelId => {
                const hotel = state.hotelUniverse.hotels.find(h => h.id === hotelId);
                if (hotel) {
                    recommendedHotels.push(hotel);
                }
            });
        }

        // Method 2: Try to extract hotel IDs (e.g., "hotel_001", "ID: 1", etc.)
        if (recommendedHotels.length === 0) {
            const idMatches = mediatorText.match(/hotel_\d+/gi);

            if (idMatches && idMatches.length > 0) {
                // Take first 3 unique IDs
                const uniqueIds = [...new Set(idMatches)].slice(0, 3);
                console.log('Found hotel IDs via regex:', uniqueIds);

                uniqueIds.forEach(hotelId => {
                    const hotel = state.hotelUniverse.hotels.find(h => h.id === hotelId);
                    if (hotel) {
                        recommendedHotels.push(hotel);
                    }
                });
            }
        }

        // Method 3: Try to match hotel names mentioned in the text
        if (recommendedHotels.length === 0) {
            console.log('Trying to match hotel names...');
            const matchedHotels = [];

            state.hotelUniverse.hotels.forEach(hotel => {
                if (mediatorText.includes(hotel.name)) {
                    matchedHotels.push(hotel);
                }
            });

            // Limit to 3
            recommendedHotels = matchedHotels.slice(0, 3);
        }
    }

    // Fallback: if still no recommendations, show top 3 by rating (combination of WiFi, safety, low noise)
    if (recommendedHotels.length === 0) {
        console.log('Using fallback: showing top rated hotels');
        recommendedHotels = [...state.hotelUniverse.hotels]
            .map(h => ({
                ...h,
                score: h.wifi_quality + h.safety_score + (6 - h.noise_level)
            }))
            .sort((a, b) => b.score - a.score)
            .slice(0, 3);
    }

    console.log('Final recommended hotels:', recommendedHotels.map(h => h.name));

    // Remove duplicates and limit to 3
    recommendedHotels = [...new Map(recommendedHotels.map(h => [h.id, h])).values()].slice(0, 3);

    elements.recommendedHotels.innerHTML = recommendedHotels.map(hotel => `
        <div class="hotel-card">
            <div class="hotel-header">
                <div class="hotel-name">${hotel.name}</div>
                <div class="hotel-city">📍 ${hotel.city}, FL</div>
            </div>
            <div class="hotel-body">
                <div class="hotel-price">
                    $${hotel.base_nightly_price}
                    <span>/night</span>
                </div>
                <div class="hotel-description">${hotel.description}</div>
                <div class="hotel-amenities">
                    ${hotel.amenities.slice(0, 5).map(a => `<span class="amenity-tag">${a}</span>`).join('')}
                </div>
                <div class="hotel-stats" style="display: grid; grid-template-columns: 1fr 1fr; gap: 0.5rem; margin-bottom: 1rem; font-size: 0.875rem; color: var(--gray-600);">
                    <div>📶 WiFi: ${hotel.wifi_quality}/5</div>
                    <div>🔊 Noise: ${hotel.noise_level}/5</div>
                    <div>🛡️ Safety: ${hotel.safety_score}/5</div>
                    <div>📏 Distance: ${hotel.distance_to_center_km}km</div>
                </div>
                ${hotel.assigned_archetype ? `<div style="margin-bottom: 1rem;"><span class="badge">${hotel.assigned_archetype.replace(/_/g, ' ')}</span></div>` : ''}
                <div class="hotel-actions">
                    <button class="btn-primary btn-small" onclick="generateItinerary('${hotel.id}')">
                        🗓️ Plan Trip
                    </button>
                    <button class="btn-secondary btn-small" onclick="viewHotelDetails('${hotel.id}')">
                        View Details
                    </button>
                </div>
            </div>
        </div>
    `).join('');
}

function displayItinerary(itinerary) {
    if (!itinerary.itinerary || itinerary.itinerary.length === 0) {
        elements.itineraryContent.innerHTML = '<p>No itinerary data available.</p>';
        return;
    }

    const attractions = itinerary.nearby_attractions || {};

    let html = `
        <div class="itinerary-header" style="margin-bottom: 1.5rem;">
            <h3>${itinerary.hotel_name}</h3>
            <p class="text-muted">${itinerary.city}, Florida | ${itinerary.total_days} Days</p>
            <p style="margin-top: 0.5rem;"><em>${itinerary.personalization_summary}</em></p>
        </div>

        <!-- Map Section -->
        <div class="map-section" style="margin-bottom: 2rem;">
            <h4 style="margin-bottom: 1rem;">📍 Location & Nearby Areas</h4>
            <div style="width: 100%; height: 300px; border-radius: var(--radius-md); overflow: hidden; box-shadow: var(--shadow-md);">
                <iframe
                    width="100%"
                    height="300"
                    frameborder="0"
                    style="border:0"
                    referrerpolicy="no-referrer-when-downgrade"
                    src="https://www.google.com/maps/embed/v1/place?key=AIzaSyBFw0Qbyq9zTFTd-tUY6dZWTgaQzuU17R8&q=${encodeURIComponent(itinerary.city + ', Florida')}&zoom=12"
                    allowfullscreen>
                </iframe>
            </div>
        </div>

        <!-- Nearby Attractions -->
        ${attractions.top_attractions && attractions.top_attractions.length > 0 ? `
        <div class="attractions-section" style="margin-bottom: 2rem;">
            <h4 style="margin-bottom: 1rem;">🎯 Top Attractions to Visit</h4>
            <div style="display: grid; grid-template-columns: repeat(auto-fill, minmax(250px, 1fr)); gap: 1rem;">
                ${attractions.top_attractions.map(attr => `
                    <div style="background: var(--gray-50); padding: 1rem; border-radius: var(--radius-md);">
                        <h5 style="margin-bottom: 0.5rem; color: var(--primary-color);">${attr.name}</h5>
                        <p style="font-size: 0.875rem; color: var(--gray-600); margin-bottom: 0.5rem;">${attr.description}</p>
                        <div style="display: flex; gap: 0.5rem; font-size: 0.75rem; color: var(--gray-500);">
                            ${attr.distance ? `<span>📏 ${attr.distance}</span>` : ''}
                            ${attr.category ? `<span>🏷️ ${attr.category}</span>` : ''}
                        </div>
                    </div>
                `).join('')}
            </div>
        </div>
        ` : ''}

        <!-- Recommended Restaurants -->
        ${attractions.restaurants && attractions.restaurants.length > 0 ? `
        <div class="restaurants-section" style="margin-bottom: 2rem;">
            <h4 style="margin-bottom: 1rem;">🍽️ Recommended Restaurants</h4>
            <div style="display: grid; grid-template-columns: repeat(auto-fill, minmax(200px, 1fr)); gap: 1rem;">
                ${attractions.restaurants.map(rest => `
                    <div style="background: var(--gray-50); padding: 1rem; border-radius: var(--radius-md);">
                        <h5 style="margin-bottom: 0.5rem; font-size: 0.95rem;">${rest.name}</h5>
                        <p style="font-size: 0.875rem; color: var(--gray-600);">${rest.cuisine}</p>
                        <p style="font-size: 0.75rem; color: var(--gray-500);">${rest.price_range}</p>
                    </div>
                `).join('')}
            </div>
        </div>
        ` : ''}

        <!-- Day-by-Day Itinerary -->
        <h4 style="margin-bottom: 1rem; margin-top: 2rem;">📅 Day-by-Day Itinerary</h4>
    `;

    itinerary.itinerary.forEach(day => {
        html += `
            <div class="day-card" style="background: var(--gray-50); padding: 1.5rem; border-radius: var(--radius-md); margin-bottom: 1rem;">
                <h4 style="margin-bottom: 1rem;">📅 Day ${day.day}: ${day.theme}</h4>

                ${day.morning ? `
                    <div style="margin-bottom: 1rem;">
                        <p><strong>🌅 ${day.morning.time}</strong></p>
                        <p><strong>${day.morning.activity}</strong></p>
                        <p class="text-muted">${day.morning.details}</p>
                        <p style="font-size: 0.875rem; font-style: italic;">💡 ${day.morning.why}</p>
                    </div>
                ` : ''}

                ${day.afternoon ? `
                    <div style="margin-bottom: 1rem;">
                        <p><strong>☀️ ${day.afternoon.time}</strong></p>
                        <p><strong>${day.afternoon.activity}</strong></p>
                        <p class="text-muted">${day.afternoon.details}</p>
                        <p style="font-size: 0.875rem; font-style: italic;">💡 ${day.afternoon.why}</p>
                    </div>
                ` : ''}

                ${day.evening ? `
                    <div style="margin-bottom: 1rem;">
                        <p><strong>🌙 ${day.evening.time}</strong></p>
                        <p><strong>${day.evening.activity}</strong></p>
                        <p class="text-muted">${day.evening.details}</p>
                        <p style="font-size: 0.875rem; font-style: italic;">💡 ${day.evening.why}</p>
                    </div>
                ` : ''}

                ${day.dining_recommendations?.length > 0 ? `
                    <div style="margin-top: 1rem; padding-top: 1rem; border-top: 1px solid var(--gray-300);">
                        <p><strong>🍽️ Dining:</strong> ${day.dining_recommendations.join(' • ')}</p>
                    </div>
                ` : ''}

                ${day.pro_tips?.length > 0 ? `
                    <div style="margin-top: 1rem;">
                        <p><strong>💎 Pro Tips:</strong></p>
                        <ul style="margin-left: 1.5rem;">
                            ${day.pro_tips.map(tip => `<li>${tip}</li>`).join('')}
                        </ul>
                    </div>
                ` : ''}
            </div>
        `;
    });

    elements.itineraryContent.innerHTML = html;
}

// Helper Functions
function switchTab(btn) {
    const tabName = btn.dataset.tab;

    // Remove active class from all tabs and contents
    document.querySelectorAll('.tab-btn').forEach(b => b.classList.remove('active'));
    document.querySelectorAll('.tab-content').forEach(c => c.classList.remove('active'));

    // Add active class to clicked tab and corresponding content
    btn.classList.add('active');
    document.getElementById(`${tabName}-content`).classList.add('active');
}

function animateLoadingSteps() {
    const steps = document.querySelectorAll('.step');
    steps.forEach(s => s.classList.remove('active'));

    let currentStep = 0;
    const interval = setInterval(() => {
        if (currentStep > 0) {
            steps[currentStep - 1].classList.remove('active');
        }
        if (currentStep < steps.length) {
            steps[currentStep].classList.add('active');
            currentStep++;
        } else {
            clearInterval(interval);
        }
    }, 1500);
}

function openModal() {
    elements.itineraryModal.classList.add('active');
}

function closeModal() {
    elements.itineraryModal.classList.remove('active');
}

function viewHotelDetails(hotelId) {
    const hotel = state.hotelUniverse.hotels.find(h => h.id === hotelId);
    if (!hotel) return;

    alert(`Hotel Details:\n\n${hotel.name}\n${hotel.city}, FL\n\nPrice: $${hotel.base_nightly_price}/night\n\n${hotel.description}\n\nArchetype: ${hotel.assigned_archetype}\nReasoning: ${hotel.archetype_reasoning}\n\nReviews:\n${hotel.reviews?.join('\n\n') || 'No reviews'}`);
}

function showNotification(message, type = 'info') {
    // Simple notification (can be enhanced with a proper notification library)
    const colors = {
        success: '#48bb78',
        error: '#f56565',
        warning: '#ed8936',
        info: '#667eea'
    };

    const notification = document.createElement('div');
    notification.style.cssText = `
        position: fixed;
        top: 20px;
        right: 20px;
        background: ${colors[type]};
        color: white;
        padding: 1rem 1.5rem;
        border-radius: 0.5rem;
        box-shadow: 0 10px 15px -3px rgba(0, 0, 0, 0.1);
        z-index: 9999;
        font-weight: 600;
        animation: slideIn 0.3s ease;
    `;
    notification.textContent = message;

    document.body.appendChild(notification);

    setTimeout(() => {
        notification.style.animation = 'slideOut 0.3s ease';
        setTimeout(() => notification.remove(), 300);
    }, 3000);
}

// Add animations
const style = document.createElement('style');
style.textContent = `
    @keyframes slideIn {
        from {
            transform: translateX(400px);
            opacity: 0;
        }
        to {
            transform: translateX(0);
            opacity: 1;
        }
    }
    @keyframes slideOut {
        from {
            transform: translateX(0);
            opacity: 1;
        }
        to {
            transform: translateX(400px);
            opacity: 0;
        }
    }
`;
document.head.appendChild(style);

// ============================================================================
// GROUP PLANNING FUNCTIONS
// ============================================================================

let groupMembers = [];
let memberIdCounter = 0;

function openGroupPlanModal() {
    const modal = document.getElementById('groupPlanModal');
    modal.classList.add('active');

    // Initialize with 2 members
    if (groupMembers.length === 0) {
        addGroupMember();
        addGroupMember();
    }
}

function closeGroupPlanModal() {
    const modal = document.getElementById('groupPlanModal');
    modal.classList.remove('active');
}

function addGroupMember() {
    if (groupMembers.length >= 5) {
        showNotification('Maximum 5 travelers allowed', 'warning');
        return;
    }

    const memberId = ++memberIdCounter;
    const member = {
        id: memberId,
        name: `Traveler ${groupMembers.length + 1}`,
        persona: {},
        priorities: {}
    };

    groupMembers.push(member);
    renderGroupMembers();
}

function removeGroupMember(memberId) {
    groupMembers = groupMembers.filter(m => m.id !== memberId);
    renderGroupMembers();
}

function renderGroupMembers() {
    const container = document.getElementById('groupMembersList');

    container.innerHTML = groupMembers.map((member, index) => `
        <div class="group-member-card" style="background: var(--gray-50); padding: 1.5rem; border-radius: var(--radius-md); margin-bottom: 1rem;">
            <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 1rem;">
                <h4 style="margin: 0;">👤 Traveler ${index + 1}</h4>
                ${groupMembers.length > 2 ? `<button class="btn-secondary btn-small" onclick="removeGroupMember(${member.id})">Remove</button>` : ''}
            </div>

            <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 1rem; margin-bottom: 1rem;">
                <div>
                    <label style="display: block; margin-bottom: 0.5rem; font-weight: 600;">Name/Role</label>
                    <input
                        type="text"
                        value="${member.name}"
                        onchange="updateMemberName(${member.id}, this.value)"
                        style="width: 100%; padding: 0.5rem; border: 2px solid var(--gray-200); border-radius: var(--radius-sm);"
                        placeholder="e.g., Parent, Teen, Grandparent"
                    />
                </div>
                <div>
                    <label style="display: block; margin-bottom: 0.5rem; font-weight: 600;">Trip Purpose</label>
                    <select
                        onchange="updateMemberPurpose(${member.id}, this.value)"
                        style="width: 100%; padding: 0.5rem; border: 2px solid var(--gray-200); border-radius: var(--radius-sm);"
                    >
                        <option value="leisure">Leisure</option>
                        <option value="business">Business</option>
                        <option value="family">Family</option>
                        <option value="romantic">Romantic</option>
                    </select>
                </div>
            </div>

            <div style="margin-bottom: 1rem;">
                <label style="display: block; margin-bottom: 0.5rem; font-weight: 600;">Preferences & Must-Haves</label>
                <textarea
                    onchange="updateMemberPreferences(${member.id}, this.value)"
                    style="width: 100%; padding: 0.5rem; border: 2px solid var(--gray-200); border-radius: var(--radius-sm); resize: vertical;"
                    rows="3"
                    placeholder="e.g., Quiet room, WiFi 5/5, pool, beach access, wheelchair accessible..."
                >${member.preferences || ''}</textarea>
            </div>

            <div style="display: grid; grid-template-columns: 1fr 1fr 1fr; gap: 1rem;">
                <div>
                    <label style="display: block; margin-bottom: 0.5rem; font-weight: 600;">Budget</label>
                    <select
                        onchange="updateMemberBudget(${member.id}, this.value)"
                        style="width: 100%; padding: 0.5rem; border: 2px solid var(--gray-200); border-radius: var(--radius-sm);"
                    >
                        <option value="low">Low ($)</option>
                        <option value="medium" selected>Medium ($$)</option>
                        <option value="high">High ($$$)</option>
                    </select>
                </div>
                <div>
                    <label style="display: block; margin-bottom: 0.5rem; font-weight: 600;">Noise Tolerance</label>
                    <select
                        onchange="updateMemberNoise(${member.id}, this.value)"
                        style="width: 100%; padding: 0.5rem; border: 2px solid var(--gray-200); border-radius: var(--radius-sm);"
                    >
                        <option value="low">Low (Quiet)</option>
                        <option value="medium" selected>Medium</option>
                        <option value="high">High (Lively)</option>
                    </select>
                </div>
                <div>
                    <label style="display: block; margin-bottom: 0.5rem; font-weight: 600;">Travel Style</label>
                    <select
                        onchange="updateMemberStyle(${member.id}, this.value)"
                        style="width: 100%; padding: 0.5rem; border: 2px solid var(--gray-200); border-radius: var(--radius-sm);"
                    >
                        <option value="slow travel">Slow Travel</option>
                        <option value="adventure">Adventure</option>
                        <option value="nightlife">Nightlife</option>
                        <option value="remote-work">Remote Work</option>
                        <option value="family-friendly">Family Friendly</option>
                    </select>
                </div>
            </div>
        </div>
    `).join('');
}

function updateMemberName(id, value) {
    const member = groupMembers.find(m => m.id === id);
    if (member) member.name = value;
}

function updateMemberPurpose(id, value) {
    const member = groupMembers.find(m => m.id === id);
    if (member) {
        if (!member.persona) member.persona = {};
        member.persona.inferred_trip_purpose = value;
    }
}

function updateMemberPreferences(id, value) {
    const member = groupMembers.find(m => m.id === id);
    if (member) member.preferences = value;
}

function updateMemberBudget(id, value) {
    const member = groupMembers.find(m => m.id === id);
    if (member) {
        if (!member.persona) member.persona = {};
        member.persona.budget_sensitivity = value;
    }
}

function updateMemberNoise(id, value) {
    const member = groupMembers.find(m => m.id === id);
    if (member) {
        if (!member.persona) member.persona = {};
        if (!member.persona.hotel_preferences) member.persona.hotel_preferences = {};
        member.persona.hotel_preferences.noise_tolerance = value;
    }
}

function updateMemberStyle(id, value) {
    const member = groupMembers.find(m => m.id === id);
    if (member) {
        if (!member.persona) member.persona = {};
        member.persona.preferred_travel_style = [value];
    }
}

async function generateGroupRecommendation() {
    if (groupMembers.length < 2) {
        showNotification('Please add at least 2 travelers', 'warning');
        return;
    }

    if (!state.hotelUniverse || !state.hotelUniverse.hotels || state.hotelUniverse.hotels.length === 0) {
        showNotification('Please generate hotels first', 'warning');
        return;
    }

    const searchBtn = document.getElementById('groupSearchBtn');
    searchBtn.disabled = true;
    searchBtn.textContent = '🤝 AI agents negotiating...';

    const resultsDiv = document.getElementById('groupResults');
    resultsDiv.innerHTML = `
        <div style="text-align: center; padding: 2rem;">
            <div class="loading-spinner" style="margin: 0 auto 1rem auto;"></div>
            <p class="loading-text">Collaborative Synthesis in progress...</p>
            <p class="text-muted" style="font-size: 0.875rem;">Analyzing ${groupMembers.length} travelers' preferences and finding Pareto optimal solutions</p>
        </div>
    `;
    resultsDiv.style.display = 'block';

    try {
        const response = await fetch(`${API_BASE}/group/recommend`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({
                group_members: groupMembers
            })
        });

        const data = await response.json();

        if (data.success) {
            displayGroupResults(data.data);
            showNotification(data.message, 'success');
        } else {
            throw new Error(data.error || 'Group recommendation failed');
        }
    } catch (error) {
        console.error('Group recommendation error:', error);
        showNotification('Failed to generate group recommendations: ' + error.message, 'error');
        resultsDiv.style.display = 'none';
    } finally {
        searchBtn.disabled = false;
        searchBtn.textContent = 'Find Consensus Hotels';
    }
}

function displayGroupResults(synthesis) {
    const resultsDiv = document.getElementById('groupResults');

    const recommendations = synthesis.recommendations || [];
    const conflictAnalysis = synthesis.conflict_analysis || {};

    let html = `
        <div class="group-synthesis-results">
            <h3 style="margin-bottom: 1rem;">🤝 Collaborative Synthesis Results</h3>

            <!-- Conflict Analysis -->
            <div style="background: var(--gray-50); padding: 1.5rem; border-radius: var(--radius-md); margin-bottom: 1.5rem;">
                <h4 style="margin-bottom: 1rem;">📊 Group Analysis</h4>
                <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 1rem;">
                    <div>
                        <strong>Group Size:</strong> ${synthesis.group_size} travelers
                    </div>
                    <div>
                        <strong>Compatibility:</strong> ${Math.round((conflictAnalysis.compatibility_score || 0.5) * 100)}%
                    </div>
                </div>
                ${conflictAnalysis.shared_preferences && conflictAnalysis.shared_preferences.length > 0 ? `
                <div style="margin-top: 1rem;">
                    <strong>Shared Preferences:</strong> ${conflictAnalysis.shared_preferences.join(', ')}
                </div>
                ` : ''}
                ${conflictAnalysis.conflicts && conflictAnalysis.conflicts.length > 0 ? `
                <div style="margin-top: 1rem;">
                    <strong>Conflicts Resolved:</strong> ${conflictAnalysis.conflicts.length}
                </div>
                ` : ''}
            </div>

            <!-- Recommended Hotels -->
            <h4 style="margin-bottom: 1rem;">🏨 Consensus Hotels (Pareto Optimal)</h4>
    `;

    recommendations.forEach((rec, index) => {
        html += `
            <div style="background: white; padding: 1.5rem; border-radius: var(--radius-lg); margin-bottom: 1.5rem; box-shadow: var(--shadow-md);">
                <div style="display: flex; justify-content: space-between; align-items: start; margin-bottom: 1rem;">
                    <div>
                        <h3 style="color: var(--primary-color); margin-bottom: 0.5rem;">${index + 1}. ${rec.hotel_name}</h3>
                        <p style="color: var(--gray-600);">Hotel ID: ${rec.hotel_id} | Pareto Score: ${Math.round((rec.pareto_score || 0) * 100)}%</p>
                    </div>
                </div>

                <div style="background: var(--gray-50); padding: 1rem; border-radius: var(--radius-md); margin-bottom: 1rem;">
                    <strong>Group Trade-off Summary:</strong>
                    <p style="margin-top: 0.5rem;">${rec.group_trade_off_summary || ''}</p>
                </div>

                <div style="background: linear-gradient(135deg, #667eea22 0%, #764ba222 100%); padding: 1rem; border-radius: var(--radius-md); margin-bottom: 1rem;">
                    <strong>Why Pareto Optimal:</strong>
                    <p style="margin-top: 0.5rem;">${rec.why_pareto_optimal || ''}</p>
                </div>

                <h4 style="margin-bottom: 1rem;">Member-Specific Fit:</h4>
                <div style="display: grid; gap: 1rem;">
                    ${Object.entries(rec.member_fit || {}).map(([memberName, fit]) => `
                        <div style="background: var(--gray-50); padding: 1rem; border-radius: var(--radius-md);">
                            <h5 style="margin-bottom: 0.5rem; color: var(--primary-color);">${memberName}</h5>

                            ${fit.needs_met && fit.needs_met.length > 0 ? `
                            <div style="margin-bottom: 0.5rem;">
                                <strong>✅ Needs Met:</strong> ${fit.needs_met.join(', ')}
                            </div>
                            ` : ''}

                            ${fit.needs_compromised && fit.needs_compromised.length > 0 ? `
                            <div style="margin-bottom: 0.5rem;">
                                <strong>⚖️ Compromised:</strong> ${fit.needs_compromised.join(', ')}
                            </div>
                            ` : ''}

                            <div style="font-size: 0.875rem; color: var(--gray-600); font-style: italic; margin-top: 0.5rem;">
                                ${fit.explanation || ''}
                            </div>
                        </div>
                    `).join('')}
                </div>
            </div>
        `;
    });

    html += '</div>';
    resultsDiv.innerHTML = html;
}

// Attach group planning event listener
document.addEventListener('DOMContentLoaded', () => {
    const groupPlanBtn = document.getElementById('groupPlanBtn');
    if (groupPlanBtn) {
        groupPlanBtn.addEventListener('click', openGroupPlanModal);
    }
});

console.log('✨ StayGenie-AI Frontend Ready!');
