Fixed case-insensitive city normalization.
Corrected minimum experience parsing to use the lowest value.
Improved duplicate detection by ignoring case differences.
Added job search by city and role keyword.
Added fresher-only filtering by default.
Sorted search results by posting date, newest first.
Built a Flask GET /jobs endpoint returning JSON.
Added tests for search filters and sorting.