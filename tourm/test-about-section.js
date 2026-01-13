// Test AirTicket About Section API integration
const axios = require('axios');

const BASE_URL = 'http://localhost:8001/api';

async function testAirTicketAboutSection() {
    console.log('🧪 Testing AirTicket About Section Integration...\n');
    
    try {
        // Test the API endpoint directly
        console.log('1️⃣ Testing API endpoint...');
        const response = await axios.get(`${BASE_URL}/airticket/about/`);
        
        console.log(`✅ API Response Status: ${response.status}`);
        console.log(`✅ Total about sections: ${response.data.count}`);
        
        if (response.data.results && response.data.results.length > 0) {
            const aboutData = response.data.results[0]; // Get the first (and likely only) about section
            
            console.log('\n📄 About Section Content:');
            console.log(`   📌 Subtitle: "${aboutData.subtitle}"`);
            console.log(`   📌 Title: "${aboutData.title}"`);
            console.log(`   📌 Description: "${aboutData.description.substring(0, 100)}..."`);
            console.log('');
            
            console.log('🎯 Three Features:');
            console.log(`   1️⃣ ${aboutData.feature1_title} (${aboutData.feature1_icon})`);
            console.log(`      → ${aboutData.feature1_description}`);
            console.log('');
            console.log(`   2️⃣ ${aboutData.feature2_title} (${aboutData.feature2_icon})`);
            console.log(`      → ${aboutData.feature2_description}`);
            console.log('');
            console.log(`   3️⃣ ${aboutData.feature3_title} (${aboutData.feature3_icon})`);
            console.log(`      → ${aboutData.feature3_description}`);
            console.log('');
            
            console.log(`🔗 Button: "${aboutData.button_text}" → ${aboutData.button_link}`);
            console.log('');
            
            console.log('✅ About Section Integration is working!\n');
            
            console.log('🌐 Access your pages:');
            console.log('   Frontend: http://localhost:3008/home-agency');
            console.log('   Admin Panel: http://localhost:8001/admin/tourism/airticketaboutsection/\n');
            
            console.log('💡 Expected changes on home-agency page:');
            console.log('   Old: "Let\'s Go Together" + "Plan Your Trip With us"');
            console.log(`   New: "${aboutData.subtitle}" + "${aboutData.title}"`);
            console.log('');
            console.log('   Old Features: Exclusive Trip, Safety First Always, Professional Guide');
            console.log(`   New Features: ${aboutData.feature1_title}, ${aboutData.feature2_title}, ${aboutData.feature3_title}`);
            
        } else {
            console.log('⚠️  No about section found in API response');
        }
        
    } catch (error) {
        console.error('❌ Error testing integration:', error.message);
        
        if (error.response) {
            console.error(`   Status: ${error.response.status}`);
            console.error(`   Data: ${JSON.stringify(error.response.data)}`);
        }
    }
}

testAirTicketAboutSection();
