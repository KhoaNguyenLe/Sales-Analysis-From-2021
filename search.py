import sqlite3

class Search:

    conn = sqlite3.connect('sales.sqlite')
    
    def department_total(self, dept):
        """
        Returns the sum of all sales within a department
        """
        ans = 0.0
        conn = sqlite3.connect('sales.sqlite')
        cur = conn.cursor()
        cur.execute('''SELECT * FROM SALES''')
        out = cur.fetchall()
        for line in out:
            if line[2] == dept:
                ans = ans + float(line[3])

        return ans

    def department_total_bydate(self, dept, date):
        """
        Returns the sum of all sales within a department on a specific date
        """
        ans = 0.0
        dat = (int(date[0:4])*1000000) + int(date[5:7] * 1000) + int(date[8:10])
        conn = sqlite3.connect('sales.sqlite')
        cur = conn.cursor()
        cur.execute('''SELECT * FROM SALES''')
        out = cur.fetchall()
        for line in out:
            time = (int(line[4][0:4])*1000000) + int(line[4][5:7] * 1000) + int(line[4][8:10])
            if dat == time and line[2] == dept:
                ans = ans + float(line[3])
        return ans


    def country_count_date_range(self, country, start_date, end_date):
        """
        Returns the number of sales to buyers in a specific country between 2 dates, inclusive
        """
        sdat = (int(start_date[0:4])*1000000) + int(start_date[5:7] * 1000) + int(start_date[8:10])
        edat = (int(end_date[0:4])*1000000) + int(end_date[5:7] * 1000) + int(end_date[8:10])
        ans = 0.0
        array = []
        conn = sqlite3.connect('sales.sqlite')
        cur = conn.cursor()
        cur.execute('''SELECT * FROM BUYERS''')
        out = cur.fetchall()
        for line in out:
            if line[4] == country:
                array.append(line)
        conn.commit()
        conn.close()
        conn = sqlite3.connect('sales.sqlite')
        cur = conn.cursor()
        cur.execute('''SELECT * FROM SALES''')
        out = cur.fetchall()
        for lines in out:
            for per in array:
                if per[0] == lines[1]:
                    time = (int(lines[4][0:4])*1000000) + int(lines[4][5:7] * 1000) + int(lines[4][8:10])
                    if time >= sdat and time <= edat:
                        ans = ans + float(lines[3])
        return ans

    def biggest_spender(self):
        docquery = f"SELECT first_name, last_name FROM buyers WHERE id = (SELECT buyer_id FROM sales GROUP BY buyer_id ORDER BY SUM(amount) DESC LIMIT 1)"
        ans = self.conn.execute(docquery).fetchone()
        return ans if ans else ('', '')

    def biggest_spenders(self, how_many, department):
        docquery = f"SELECT b.first_name, b.last_name, SUM(s.amount) as total_amount FROM sales s JOIN buyers b ON s.buyer_id = b.id WHERE s.department = ? GROUP BY b.id ORDER BY total_amount DESC LIMIT ?"
        ans = self.conn.execute(docquery, (department, how_many)).fetchall()
        return ans if ans else []
