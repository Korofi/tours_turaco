// Test AirTicket destinations API integration
const axios = require('axios');

const BASE_URL = 'http://localhost:8001/api';

async function testAirTicketDestinations() {
    console.log('🧪 Testing AirTicket Destinations Integration...\n');
    
    try {
        // Test the API endpoint directly
        console.log('1️⃣ Testing API endpoint...');
        const response = await axios.get(`${BASE_URL}/airticket/destinations/`);
        
        console.log(`✅ API Response Status: ${response.status}`);
        console.log(`✅ Total destinations: ${response.data.count}`);
        
        if (response.data.results && response.data.results.length > 0) {
            console.log('\n📍 Destination details:');
            response.data.results.forEach((dest, index) => {
                console.log(`   ${index + 1}. ${dest.name}`);
                console.log(`      - City: ${dest.city}, ${dest.country}`);
                console.log(`      - Airport: ${dest.airport_code}`);
                console.log(`      - Price: $${dest.starting_price}`);
                console.log(`      - Featured: ${dest.featured ? '⭐' : '❌'}`);
                console.log(`      - Image: ${dest.main_image_url || 'No image'}`);
                console.log('');
            });
            
            console.log('✅ Integration is working! Your AirTicket destinations should now appear on the home-agency page.\n');
            
            console.log('🌐 Access your pages:');
            console.log('   Frontend: http://localhost:3008/home-agency');
            console.log('   Admin Panel: http://localhost:8001/admin/tourism/airticketdestination/\n');
            
        } else {
            console.log('⚠️  No destinations found in API response');
        }
        
    } catch (error) {
        console.error('❌ Error testing integration:', error.message);
        
        if (error.response) {
            console.error(`   Status: ${error.response.status}`);
            console.error(`   Data: ${JSON.stringify(error.response.data)}`);
        }
    }
}

testAirTicketDestinations();
