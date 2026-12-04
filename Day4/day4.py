import polars as pl
from io import StringIO

class Day4:
    # Today is the first day where optimizing the query was necessary
    # Part 1 is fast, part 2 is slow (due to the CROSS JOIN)
    # Applying some minor tweaks (dropping the DISTINCT mostly) makes it run
    # in a reasonable amount of time (~20s on my laptop)
    def __init__(self, filename):
        with open(filename) as f:
            rows = f.read().split("\n")[:-1]
            processed_rows = ["Barcode_id,Char_id,Char"]
            for barcode_id,row in enumerate(rows):
                for char_id,char in enumerate(row):
                    processed_rows.append(",".join([str(barcode_id), str(char_id), char]))
            csv = "\n".join(processed_rows)
            
        db = pl.read_csv(StringIO(csv), has_header=True).with_row_index("id")
        nums = pl.DataFrame(range(1,11)); nums.columns=["Number"]
        ctx = pl.SQLContext(db=db, nums=nums)
        part1_query = """
            WITH helper AS (
                SELECT  db.Barcode_id,
                        db.Char_id AS Original_char_id,
                        db.Char_id % periods.Number AS Char_id_with_period,
                        db.Char,
                        periods.Number AS period
                FROM db
                CROSS JOIN nums AS periods
            ),
            unique_counts AS (
                SELECT  Barcode_id,
                        period,
                        Char_id_with_period,
                        COUNT(DISTINCT CASE WHEN Char <> '?' THEN Char END) AS unique_values
                FROM helper
                GROUP BY Barcode_id, Char_id_with_period, period
            ),
            -- this table has for every Barcode id and for every given period, 
            -- the number of unique characters for each Char_id_with_period
            -- a period is valid IFF for all Char_id_with_period, unique_values = 1
            valid_periods AS (
                SELECT Barcode_id, period, MAX(unique_values) AS max_unique_values
                FROM unique_counts
                GROUP BY Barcode_id, period
            ),
            calculations AS (
                SELECT Barcode_id, MIN(period)
                FROM valid_periods
                WHERE max_unique_values <= 1
                GROUP BY Barcode_id
                ORDER BY Barcode_id            
            )
            SELECT SUM(period)
            FROM calculations
        """        
        print(ctx.execute(part1_query).collect())

        part2_query = """
            WITH preprocessed AS (
                SELECT  db.Char,
                        periods.id + 1 AS Period,
                        db.id % (periods.id + 1) AS id_with_period
                FROM db
                CROSS JOIN db AS periods
                WHERE db.Char <> '?'
            ),
            unique_counts AS (
                SELECT  Period,
                        id_with_period,
                        MIN(Char) = MAX(Char) AS has_unique_value
                FROM preprocessed
                GROUP BY Period, id_with_period
            )
            SELECT  Period,
                    MIN(has_unique_value) AS is_valid
            FROM unique_counts
            GROUP BY Period
            ORDER BY is_valid DESC, Period
            LIMIT 1
        """
        print(ctx.execute(part2_query).collect())

        
print("===SAMPLE===")
Day4("sample_input.txt")
print("===REAL===")
Day4("input.txt")