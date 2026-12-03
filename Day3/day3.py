import polars as pl

class Day3:
    def __init__(self, filename):
        with open(filename, "r") as f:
            trees = []
            rows = f.read().split("\n")[:-1]
            for x in range(len(rows[0])):
                for y in range(len(rows)):
                    if rows[y][x] == "#":
                        trees.append({"x":x,"y":y})
                        
        db = pl.DataFrame(trees).with_row_index()
        ctx = pl.SQLContext(db=db)
        part1_query = """
        WITH squares AS (
            SELECT  ROW_NUMBER() AS id,
                    top_left.x AS x_top_left, top_left.y AS y_top_left,
                    top_right.x AS x_top_right, top_right.y AS y_top_right,
                    bot_left.x AS x_bot_left, bot_left.y AS y_bot_left,
                    bot_right.x AS x_bot_right, bot_right.y AS y_bot_right
            FROM db AS top_left
            CROSS JOIN db AS top_right
            CROSS JOIN db AS bot_left
            CROSS JOIN db AS bot_right
            WHERE   top_left.y = top_right.y AND 
                    top_left.x = bot_left.x AND
                    top_right.x = bot_right.x AND
                    bot_left.y = bot_right.y AND
                    top_left.x < top_right.x AND
                    bot_left.y > top_left.y AND -- redundant, but fully defines a non-degenerate rectangle
                                        
                    bot_left.y = top_left.y + (top_right.x-top_left.x) -- restriction that defines a square: vert side = hor side
        )
        SELECT MAX(id) from squares
        """
        print(ctx.execute(part1_query).collect())
        
        part2_query = """
        WITH squares AS (
            SELECT  ROW_NUMBER() AS id,
                    a.x AS x_a, a.y AS y_a,
                    b.x AS x_b, b.y AS y_b,
                    c.x AS x_c, c.y AS y_c,
                    d.x AS x_d, d.y AS y_d
            FROM db AS a
            CROSS JOIN db AS b
            CROSS JOIN db AS c
            CROSS JOIN db AS d
            WHERE   a.x < b.x AND
                    a.y <= b.y AND
                    a.index != b.index AND
                    a.index != c.index AND
                    a.index != d.index AND
                    c.x = b.x - (b.y - a.y) AND
                    c.y = b.y + (b.x - a.x) AND
                    d.x = c.x - (c.y - b.y) AND
                    d.y = c.y + (c.x - b.x)
        )
        SELECT MAX(id) from squares
        """
        print(ctx.execute(part2_query).collect())

print("===SAMPLE===")
Day3("sample_input.txt")
print("===REAL===")
Day3("input.txt")