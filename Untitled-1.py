<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Scholarship & Financial Aid Platform</title>
    <link rel="stylesheet" href="style.css">
    <link href="https://fonts.googleapis.com/css2?family=Roboto:wght@400;700&display=swap" rel="stylesheet">
</head>
<body>

    <header>
        <div class="container">
            <h1>Scholarship & Financial Aid Hub</h1>
            <nav>
                <a href="#">Home</a>
                <a href="#">My Applications</a>
                <a href="#">Financial Aid</a>
                <a href="#">Profile</a>
            </nav>
        </div>
    </header>

    <main>
        <div class="container">
            <section class="search-section">
                <h2>Find Your Scholarship</h2>
                <div class="search-bar">
                    <input type="text" placeholder="Search for scholarships...">
                    <button>Search</button>
                </div>
            </section>

            <section class="content-section">
                <aside class="filters">
                    <h3>Filters</h3>
                    <div class="filter-group">
                        <h4>Category</h4>
                        <label><input type="checkbox"> STEM</label>
                        <label><input type="checkbox"> Arts</label>
                        <label><input type="checkbox"> Business</label>
                        </div>
                    <div class="filter-group">
                        <h4>Deadline</h4>
                        <label><input type="checkbox"> Next 30 Days</label>
                        <label><input type="checkbox"> Next 60 Days</label>
                    </div>
                    <div class="filter-group">
                        <h4>Amount</h4>
                        <label><input type="checkbox"> $1,000 - $5,000</label>
                        <label><input type="checkbox"> $5,000+</label>
                    </div>
                </aside>

                <section class="scholarship-listings">
                    <h3>Available Scholarships</h3>
                    <div class="scholarship-card">
                        <h4>The Tech Innovator Scholarship</h4>
                        <p class="description">Awarded to students pursuing degrees in computer science or engineering.</p>
                        <p class="details"><strong>Amount:</strong> $10,000</p>
                        <p class="details"><strong>Deadline:</strong> Oct 30, 2025</p>
                        <button class="apply-btn">Apply Now</button>
                    </div>

                    <div class="scholarship-card">
                        <h4>Future Leaders of America Grant</h4>
                        <p class="description">For students demonstrating outstanding leadership and community involvement.</p>
                        <p class="details"><strong>Amount:</strong> $5,000</p>
                        <p class="details"><strong>Deadline:</strong> Nov 15, 2025</p>
                        <button class="apply-btn">Apply Now</button>
                    </div>
                    
                    </section>
            </section>
        </div>
    </main>

    <footer>
        <div class="container">
            <p>&copy; 2025 Scholarship Hub. All rights reserved.</p>
        </div>
    </footer>

</body>
</html>