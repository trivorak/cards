import sqlite3


def execSQL(dbname, sqlstatement):
    try:
        con = sqlite3.connect(database=dbname)
        cur = con.cursor()

        res = cur.execute(sqlstatement)
        recs = cur.fetchall()

        columns = [column[0] for column in res.description]
        results = []

        for row in recs:
            results.append(dict(zip(columns, row)))

        cur.close()
        return results

    except:
        pass


def insert_into(dbname, tblname, cols, vals):
    colnames = "[" + "], [".join(cols) + "]"
    values = "'" + "', '".join(map(str, vals)) + "'"
    # print(values)
    con = sqlite3.connect(database=dbname)
    cur = con.cursor()

    db_cmd = (
        "INSERT INTO "
        + "["
        + tblname
        + "]"
        + " ("
        + colnames
        + ")"
        + " VALUES "
        + "("
        + values
        + ")"
    )

    res = cur.execute(db_cmd)
    con.commit()

    cur.close()


def execSQLChange(dbname, sqlstatement):
    con = sqlite3.connect(database=dbname)
    cur = con.cursor()

    # first thing, we need to get a list of the Parts that went through quality during a certain time frame
    # things to test are CHARG_BATCH_NUMBER, MATERIAL_DOC_NUMBER

    res = cur.execute(sqlstatement)

    con.commit()

    cur.close()
    return res
