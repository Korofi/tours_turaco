// Simple test to verify API connectivity
const API_BASE_URL = "/api";

async function testTourOffersAPI() {
    try {
        console.log('Testing TourOffers API...');
        
        // Test featured offers endpoint
        const response = await fetch(`${API_BASE_URL}/tour/offers/featured/`);
        
        if (!response.ok) {
            throw new Error(`HTTP error! status: ${response.status}`);
        }
        
        const data = await response.json();
        console.log('✅ API Response successful!');
        console.log(`📊 Number of featured offers: ${data.length}`);
        console.log('📋 Sample offer data:');
        
        if (data.length > 0) {
            const sampleOffer = data[0];
            console.log({
                id: sampleOffer.id,
                title: sampleOffer.title,
                main_title: sampleOffer.main_title,
                price: sampleOffer.price,
                discount_percentage: sampleOffer.discount_percentage,
                is_expired: sampleOffer.is_expired,
                time_remaining: sampleOffer.time_remaining
            });
        }
        
        return { success: true, data };
    } catch (error) {
        console.error('❌ API test failed:', error);
        return { success: false, error: error.message };
    }
}

// Run the test
testTourOffersAPI();
