import polars as pl

class Day1:
    def __init__(self, filename):
        db = pl.read_csv(filename, has_header=False, new_columns=["id"])
        part1_query = """
        WITH top3 AS (
            SELECT
                id, COUNT(*) AS Occurrences,
                FROM self
                GROUP BY id
                ORDER BY Occurrences DESC
            LIMIT 3
        )
        SELECT CAST(
            ROUND(EXP(SUM(LN(id)))) -- this supports arbitrary length columns. For top 3, one could multiply the values directly
            AS INT64)
        AS part1_solution
        FROM top3
        """
        print(db.sql(part1_query))
        
        part2_query = """
            WITH bot3 AS (
                SELECT
                    id, COUNT(*) AS Occurrences
                    FROM self
                    GROUP BY id
                    ORDER BY Occurrences ASC
                LIMIT 3
            )
            SELECT CAST(
                ROUND(EXP(SUM(LN(id))))
                AS INT64)
            AS part2_solution
            FROM bot3
        """
        print(db.sql(part2_query))
        

print("===SAMPLE===")
Day1("sample_input.txt")
print("===REAL===")
Day1("input.txt")