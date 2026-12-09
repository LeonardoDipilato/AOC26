# Advent of Code 2026: SQL / Python edition
**Language**: SQL (until Day 4) / Python (with `numpy` and others when I feel like it)

My SQL knowledge stops at [Bobby Tables](https://xkcd.com/327/), so I decided that this year I'd use AoC as a learning opportunity to learn some SQL.

I expect this to become unfeasible at later stages (Day 4 or 5 probably? Will update the README upon actual failure to do so), so I'll just switch to Python at that point. [EDIT: it was, indeed, Day 5. I still feel like I learned a lot until Day 4]

As such, to keep the repo somewhat consistent, I'm structuring each day in Python already, which does the pre-processing of the input files into a `polars` dataframe (my second learning opportunity), and then I query the `polars` dataframe exclusively using queries in `polars` (either with .sql() or .execute()).

The Python part is in pure Python + `numpy`. Although it makes AoC substantially easier sometimes, I like writing cool (and sometimes impractical) vectorized operations, which is why I'm also allowing the use of `numpy`. Also I am NOT implementing a linear solver by hand every year. I MIGHT also consider the idea of using `pysat`, which I learned earlier this year.

My code is NOT meant to be readable, maintainable, or efficient. I'm usually a believer in DRY, but you WILL see copy-pasted code here since it's more of a one-and-done thing.

None of my code is AI-generated. I use AI everyday at work, and I've been writing less and less code every day; AoC is my yearly opportunity to brush up on coding skills and to just have some fun coming up with weird solutions to weird problems.