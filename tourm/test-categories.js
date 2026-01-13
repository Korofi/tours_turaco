// Test AirTicket categories API integration
const axios = require('axios');

const BASE_URL = 'http://localhost:8001/api';

async function testAirTicketCategories() {
    console.log('🧪 Testing AirTicket Categories Integration...\n');
    
    try {
        // Test the API endpoint directly
        console.log('1️⃣ Testing API endpoint...');
        const response = await axios.get(`${BASE_URL}/airticket/categories/`);
        
        console.log(`✅ API Response Status: ${response.status}`);
        console.log(`✅ Total categories: ${response.data.count}`);
        
        if (response.data.results && response.data.results.length > 0) {
            console.log('\n📂 Category details:');
            response.data.results.forEach((cat, index) => {
                console.log(`   ${index + 1}. ${cat.name}`);
                console.log(`      - Slug: ${cat.slug}`);
                console.log(`      - Price Range: ${cat.price_range}`);
                console.log(`      - Features: ${cat.features.replace(/\n/g, ', ')}`);
                console.log(`      - Order: ${cat.order}`);
                console.log(`      - Active: ${cat.is_active ? '✅' : '❌'}`);
                console.log('');
            });
            
            console.log('✅ Categories Integration is working! Your AirTicket categories should now appear on the home-agency page.\n');
            
            console.log('🌐 Access your pages:');
            console.log('   Frontend: http://localhost:3008/home-agency');
            console.log('   Admin Panel: http://localhost:8001/admin/tourism/airticketcategory/\n');
            
            console.log('💡 Expected categories to replace:');
            console.log('   Instead of: Cruises, Hiking, Airbirds');
            console.log(`   You should see: ${response.data.results.map(c => c.name).join(', ')}`);
            
        } else {
            console.log('⚠️  No categories found in API response');
        }
        
    } catch (error) {
        console.error('❌ Error testing integration:', error.message);
        
        if (error.response) {
            console.error(`   Status: ${error.response.status}`);
            console.error(`   Data: ${JSON.stringify(error.response.data)}`);
        }
    }
}

testAirTicketCategories();
