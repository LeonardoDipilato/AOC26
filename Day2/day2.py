import polars as pl
from io import StringIO

class Day2:
    def __init__(self, filename):
        with open(filename, "r") as f:
            db = pl.read_csv(StringIO(",".join(f.read())), has_header=False)
        db=db.transpose(column_names=["Instruction"]).head(-1).with_row_index("Step")
        waypoint_map = pl.read_csv(StringIO("r,o,y,g,b,v"), has_header=False).transpose(column_names=["Waypoint"])
        waypoint_map=waypoint_map.with_row_index("Position")
        ctx = pl.SQLContext(db=db, waypoint_map=waypoint_map)
        part1_query = """
            WITH encoded AS (
                SELECT Step, Instruction, Position, Step + 1 AS Next_step
                FROM db
                LEFT JOIN waypoint_map
                ON db.Instruction = waypoint_map.Waypoint
                ORDER BY Step
            ),
            calculations AS (
                SELECT  cur.Step,
                        cur.Position AS New_position,
                        prev.Position AS Prev_position,
                        IF (Prev_position IS NULL,
                                (New_position-0+5) % 6 + 1,
                                (New_position-Prev_position+5) % 6 + 1
                            )  AS Distance_traveled
                FROM encoded AS cur
                LEFT JOIN encoded AS prev
                    ON cur.Step = prev.Next_step
                ORDER BY Step
            )
            SELECT SUM(Distance_traveled) FROM calculations
        """
        print(ctx.execute(part1_query).collect())
        part2_query = """
            WITH pre_encoded AS (
                SELECT  Instruction,
                        Position,
                        ROW_NUMBER() OVER (
                            ORDER BY CASE WHEN waypoint_map.Position = 0 THEN 6 ELSE waypoint_map.Position END DESC
                        ) - 1 AS Step
                FROM db
                LEFT JOIN waypoint_map
                ON db.Instruction = waypoint_map.Waypoint
                ORDER BY Position DESC
            ),
            
            encoded AS (
                SELECT Step, Instruction, pre_encoded.Position, Step + 1 AS Next_step
                FROM pre_encoded
                LEFT JOIN waypoint_map
                ON pre_encoded.Instruction = waypoint_map.Waypoint
                ORDER BY Position
            ),
            
            calculations AS (
                SELECT  cur.Step,
                        cur.Position AS New_position,
                        prev.Position AS Prev_position,
                        IF (Prev_position IS NULL,
                                (New_position-0+5) % 6 + 1,
                                (New_position-Prev_position+5) % 6 + 1
                            )  AS Distance_traveled
                FROM encoded AS cur
                LEFT JOIN encoded AS prev
                    ON cur.Step = prev.Next_step
                ORDER BY Step
            )
            -- SELECT * from calculations
            SELECT SUM(Distance_traveled) FROM calculations
        """ 
               
        print(ctx.execute(part2_query).collect())


print("===SAMPLE===")
Day2("sample_input.txt")
print("===REAL===")
Day2("input.txt")