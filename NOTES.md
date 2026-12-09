Implementation:

-What Was Broken:

1.Fixed the indentation issue in normalize_city() that was stopping the code from running.

2.Fixed experience parsing using min() so jobs like "0-2 yrs" are correctly considered for freshers.

3.Fixed duplicate detection so capitalization differences don't create duplicate jobs.

-What I Changed:

4.Removed URL tracking parameters like utm_source, gclid and fbclid while checking duplicates.

5.Improved city normalization to handle different city names and capitalization.

6.Used pathlib to make sure the jobs data loads regardless of the folder from which the program is run.

-What I Added:

7.Added a search() function to filter jobs by city, role and fresher eligibility.

8.Added an HTTP /jobs API using Python's built-in http.server module to return results as JSON.

9.Added four tests for search and API functionality. All seven tests are passing.

-What I Didn't Use:

10.Avoided Flask, Django and database integration to keep the project simple and avoid extra dependencies.
