// Debug AirTicket About Section API from React perspective
const axios = require('axios');

const BASE_URL = 'http://localhost:8001/api';

async function debugAboutSectionAPI() {
    console.log('🔍 Debugging AirTicket About Section API...\n');
    
    try {
        // Test the exact API call the React app should make
        console.log('1️⃣ Testing API call from React perspective...');
        const response = await axios.get(`${BASE_URL}/airticket/about/`, {
            headers: {
                'Origin': 'http://localhost:3008',
                'Content-Type': 'application/json'
            }
        });
        
        console.log(`✅ API Response Status: ${response.status}`);
        console.log(`✅ Data Count: ${response.data.count}`);
        
        if (response.data.results && response.data.results.length > 0) {
            const aboutData = response.data.results[0];
            
            console.log('\n📊 Current API Data vs Expected Frontend Display:');
            console.log('─'.repeat(60));
            console.log(`API Subtitle: "${aboutData.subtitle}"`);
            console.log(`Expected on Frontend: Should replace "Let's Go Together"`);
            console.log('');
            console.log(`API Title: "${aboutData.title}"`);
            console.log(`Expected on Frontend: Should replace "Plan Your Trip With us"`);
            console.log('');
            console.log('📝 Features Comparison:');
            console.log(`  API Feature 1: "${aboutData.feature1_title}" | Expected: Should replace "Exclusive Trip"`);
            console.log(`  API Feature 2: "${aboutData.feature2_title}" | Expected: Should replace "Safety First Always"`);
            console.log(`  API Feature 3: "${aboutData.feature3_title}" | Expected: Should replace "Professional Guide"`);
            
            console.log('\n🖼️ Image Status:');
            console.log(`  Image1: ${aboutData.image1 || 'null'} (${aboutData.image1_url || 'no URL'})`);
            console.log(`  Image2: ${aboutData.image2 || 'null'} (${aboutData.image2_url || 'no URL'})`);
            console.log(`  Image3: ${aboutData.image3 || 'null'} (${aboutData.image3_url || 'no URL'})`);
            
            console.log('\n🎯 Diagnosis:');
            console.log('✅ API is working correctly');
            console.log('✅ Data is available and formatted properly');
            console.log('❓ Issue is likely in React component data binding');
            console.log('');
            console.log('🔧 Possible Issues:');
            console.log('   1. React component not receiving API data');
            console.log('   2. Context state not updating properly');  
            console.log('   3. Component using fallback data instead of API data');
            console.log('   4. Caching issue in browser');
            
        } else {
            console.log('⚠️  No data found in API response');
        }
        
    } catch (error) {
        console.error('❌ Error in API call:', error.message);
        
        if (error.response) {
            console.error(`   Status: ${error.response.status}`);
            console.error(`   Data: ${JSON.stringify(error.response.data)}`);
        } else if (error.code === 'ECONNREFUSED') {
            console.error('   🚨 Backend server is not running or not accessible');
        }
    }
}

debugAboutSectionAPI();
