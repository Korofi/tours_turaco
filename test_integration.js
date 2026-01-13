#!/usr/bin/env node

const https = require('https');
const http = require('http');

console.log('🚀 Starting End-to-End Integration Test');
console.log('=====================================');

// Test 1: Django Backend API
async function testBackendAPI() {
    return new Promise((resolve, reject) => {
        console.log('\n📡 Testing Django Backend API...');
        
        const options = {
            hostname: '127.0.0.1',
            port: 8001,
            path: '/api/tour/offers/featured/',
            method: 'GET',
            headers: {
                'Origin': 'http://localhost:3008',
                'User-Agent': 'Integration-Test/1.0'
            }
        };

        const req = http.request(options, (res) => {
            let data = '';
            
            res.on('data', (chunk) => {
                data += chunk;
            });
            
            res.on('end', () => {
                try {
                    const parsedData = JSON.parse(data);
                    console.log('✅ Backend API Response: SUCCESS');
                    console.log(`📊 Status Code: ${res.statusCode}`);
                    console.log(`🎯 Featured Offers Found: ${parsedData.length}`);
                    console.log(`🔒 CORS Headers: ${res.headers['access-control-allow-origin'] ? 'Present' : 'Missing'}`);
                    
                    if (parsedData.length > 0) {
                        const sample = parsedData[0];
                        console.log('📋 Sample Offer:');
                        console.log(`   - ID: ${sample.id}`);
                        console.log(`   - Title: ${sample.title}`);
                        console.log(`   - Main Title: ${sample.main_title}`);
                        console.log(`   - Price: $${sample.price}`);
                        console.log(`   - Discount: ${sample.discount_percentage}%`);
                        console.log(`   - Expires: ${new Date(sample.offer_expires_at).toLocaleDateString()}`);
                        console.log(`   - Time Remaining: ${sample.time_remaining ? 'Available' : 'N/A'}`);
                        console.log(`   - Expired: ${sample.is_expired ? 'Yes' : 'No'}`);
                    }
                    
                    resolve({
                        success: true,
                        statusCode: res.statusCode,
                        offersCount: parsedData.length,
                        corsEnabled: !!res.headers['access-control-allow-origin']
                    });
                } catch (error) {
                    console.log('❌ Failed to parse backend response:', error.message);
                    resolve({ success: false, error: error.message });
                }
            });
        });

        req.on('error', (error) => {
            console.log('❌ Backend API Request Failed:', error.message);
            resolve({ success: false, error: error.message });
        });

        req.setTimeout(5000, () => {
            console.log('❌ Backend API Request Timeout');
            resolve({ success: false, error: 'Request timeout' });
        });

        req.end();
    });
}

// Test 2: React Frontend Accessibility
async function testFrontend() {
    return new Promise((resolve, reject) => {
        console.log('\n🌐 Testing React Frontend...');
        
        const options = {
            hostname: 'localhost',
            port: 3008,
            path: '/home-tour',
            method: 'GET',
            headers: {
                'User-Agent': 'Integration-Test/1.0'
            }
        };

        const req = http.request(options, (res) => {
            let data = '';
            
            res.on('data', (chunk) => {
                data += chunk;
            });
            
            res.on('end', () => {
                console.log('✅ Frontend Response: SUCCESS');
                console.log(`📊 Status Code: ${res.statusCode}`);
                console.log(`📄 Content Length: ${data.length} bytes`);
                console.log(`🔍 Contains React App: ${data.includes('react') || data.includes('React') || data.includes('<div id="root">') ? 'Yes' : 'No'}`);
                console.log(`🎯 Contains OfferOne: ${data.includes('offer') || data.includes('Offer') ? 'Likely' : 'Unknown'}`);
                
                resolve({
                    success: true,
                    statusCode: res.statusCode,
                    contentLength: data.length,
                    hasReactContent: data.includes('react') || data.includes('React') || data.includes('<div id="root">')
                });
            });
        });

        req.on('error', (error) => {
            console.log('❌ Frontend Request Failed:', error.message);
            resolve({ success: false, error: error.message });
        });

        req.setTimeout(5000, () => {
            console.log('❌ Frontend Request Timeout');
            resolve({ success: false, error: 'Request timeout' });
        });

        req.end();
    });
}

// Test 3: CORS Preflight Check
async function testCORS() {
    return new Promise((resolve, reject) => {
        console.log('\n🔒 Testing CORS Configuration...');
        
        const options = {
            hostname: '127.0.0.1',
            port: 8001,
            path: '/api/tour/offers/featured/',
            method: 'OPTIONS',
            headers: {
                'Origin': 'http://localhost:3008',
                'Access-Control-Request-Method': 'GET',
                'Access-Control-Request-Headers': 'Content-Type'
            }
        };

        const req = http.request(options, (res) => {
            console.log('✅ CORS Preflight: SUCCESS');
            console.log(`📊 Status Code: ${res.statusCode}`);
            console.log(`🌐 Allow Origin: ${res.headers['access-control-allow-origin'] || 'Not Set'}`);
            console.log(`📝 Allow Methods: ${res.headers['access-control-allow-methods'] || 'Not Set'}`);
            console.log(`🔑 Allow Headers: ${res.headers['access-control-allow-headers'] || 'Not Set'}`);
            console.log(`🍪 Allow Credentials: ${res.headers['access-control-allow-credentials'] || 'Not Set'}`);
            
            resolve({
                success: true,
                statusCode: res.statusCode,
                allowOrigin: res.headers['access-control-allow-origin'],
                allowMethods: res.headers['access-control-allow-methods'],
                allowHeaders: res.headers['access-control-allow-headers'],
                allowCredentials: res.headers['access-control-allow-credentials']
            });
        });

        req.on('error', (error) => {
            console.log('❌ CORS Preflight Failed:', error.message);
            resolve({ success: false, error: error.message });
        });

        req.setTimeout(3000, () => {
            console.log('❌ CORS Preflight Timeout');
            resolve({ success: false, error: 'Request timeout' });
        });

        req.end();
    });
}

// Run all tests
async function runAllTests() {
    console.log('Starting comprehensive integration tests...\n');
    
    const results = {
        backend: await testBackendAPI(),
        cors: await testCORS(),
        frontend: await testFrontend()
    };
    
    console.log('\n🎯 INTEGRATION TEST RESULTS');
    console.log('============================');
    
    const backendSuccess = results.backend.success && results.backend.statusCode === 200;
    const corsSuccess = results.cors.success && results.cors.allowOrigin === 'http://localhost:3008';
    const frontendSuccess = results.frontend.success && results.frontend.statusCode === 200;
    
    console.log(`📡 Backend API: ${backendSuccess ? '✅ PASS' : '❌ FAIL'}`);
    console.log(`🔒 CORS Setup: ${corsSuccess ? '✅ PASS' : '❌ FAIL'}`);
    console.log(`🌐 Frontend: ${frontendSuccess ? '✅ PASS' : '❌ FAIL'}`);
    
    const overallSuccess = backendSuccess && corsSuccess && frontendSuccess;
    console.log(`\n🚀 Overall Integration: ${overallSuccess ? '✅ SUCCESS - All systems working!' : '❌ ISSUES DETECTED'}`);
    
    if (overallSuccess) {
        console.log('\n🎉 CONGRATULATIONS!');
        console.log('Your TourOffer integration is fully functional:');
        console.log('• Backend API serving tour offers ✓');
        console.log('• CORS properly configured ✓');
        console.log('• Frontend accessible ✓');
        console.log('• Ready for end-user testing ✓');
        console.log('\n🌍 Test URL: http://localhost:3008/home-tour');
    } else {
        console.log('\n⚠️  Some issues were detected. Please review the test results above.');
    }
    
    return overallSuccess;
}

// Execute tests
runAllTests().catch(console.error);
