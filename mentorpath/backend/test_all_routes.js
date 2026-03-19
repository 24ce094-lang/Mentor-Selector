const routes = [
  './src/routes/mentorSearch.routes.js',
  './src/routes/mentors.routes.js',
  './src/routes/domains.routes.js',
  './src/routes/courses.routes.js',
  './src/routes/certifications.routes.js',
  './src/routes/auth.routes.js'
];

async function testRoutes() {
  for (const route of routes) {
    try {
      await import(route);
      console.log(`[OK] ${route}`);
    } catch (e) {
      console.log(`[FAIL] ${route}: ${e.message}`);
    }
  }
}

testRoutes();
