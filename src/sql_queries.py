import sqlite3
import pandas as pd


def execute_query(db_path: str, query: str) -> pd.DataFrame:
    """Выполняет SQL-запрос и возвращает результат в виде DataFrame"""
    with sqlite3.connect(db_path) as conn:
        return pd.read_sql_query(query, conn)


def main():
    db_path = "../data/processed/hr_database.db"

    queries = {
        "Топ-5 стран по зарплате": """
            SELECT Country, AVG(Salary_INR) AS avg_salary
            FROM Locations l JOIN Employees e ON l.id = e.location_id
            GROUP BY 1
            ORDER BY 2 DESC
            LIMIT 5
            """,

        "Соотношение удаленных и офисных сотрудников": """
            SELECT name AS work_mode,
                   COUNT(*) AS employee_count,
                   CONCAT(ROUND(COUNT(*) * 100.0 / (SELECT COUNT(work_mode_id)
                                                FROM Employees), 2), "%") AS percentage
            FROM Work_Modes wm JOIN Employees e ON wm.id = e.work_mode_id
            GROUP BY 1
            """,

        "Топ-5 отделов по средней зарплате": """
            SELECT name AS department, 
                   ROUND(AVG(SALARY_INR), 2) AS avg_salary
            FROM Departments d 
            JOIN Employees e ON d.id = e.department_id
            GROUP BY name
            ORDER BY avg_salary DESC
            """,

        "Топ-5 профессий по средней зарплате": """
            SELECT name AS profession, 
                   ROUND(AVG(SALARY_INR), 2) AS avg_salary
            FROM Job_Titles jt 
            JOIN Employees e ON jt.id = e.job_title_id
            GROUP BY name
            ORDER BY avg_salary DESC
            LIMIT 5
            """,

        "Сравнение средней производительности между удаленными и офисными сотрудниками": """
            SELECT name AS work_mode, ROUND(AVG(Performance_Rating), 2) AS performance_rating
            FROM Work_Modes wm JOIN Employees e ON wm.id = e.work_mode_id
            GROUP BY 1
            """,

        "Процент уволившихся сотрудников в разрезе стран": """
            SELECT l.Country AS country,
                   CONCAT(ROUND(COUNT(*) * 100.0 / (SELECT COUNT(*)
                                                    FROM Employees e JOIN Statuses s ON e.status_id = s.id 
                                                    WHERE s.name = "Resigned"), 2), "%") AS resigned_percentage
            FROM Employees e
            JOIN Statuses s
            JOIN Locations l ON e.status_id = s.id AND e.location_id = l.id
            WHERE s.name = "Resigned"
            GROUP BY 1
            ORDER BY ROUND(COUNT(*) * 100.0 / (SELECT COUNT(*)
                                               FROM Employees e JOIN Statuses s ON e.status_id = s.id 
                                               WHERE s.name = "Resigned"), 2) DESC       
            """,

        "Процент уволившихся сотрудников в разрезе отделов": """
             SELECT d.name AS department,
                    CONCAT(ROUND(COUNT(*) * 100.0 / (SELECT COUNT(*)
                                                     FROM Employees e JOIN Statuses s ON e.status_id = s.id 
                                                     WHERE s.name = "Resigned"), 2), "%") AS resigned_percentage
            FROM Employees e
            JOIN Statuses s
            JOIN Departments d ON e.status_id = s.id AND e.department_id = d.id
            WHERE s.name = "Resigned"
            GROUP BY 1
            ORDER BY ROUND(COUNT(*) * 100.0 / (SELECT COUNT(*)
                                               FROM Employees e JOIN Statuses s ON e.status_id = s.id 
                                               WHERE s.name = "Resigned"), 2) DESC       
            """,

        "Зависимость зарплаты от опыта работы": """
            SELECT Experience_Years, AVG(Salary_INR) AS avg_salary
            FROM Employees
            GROUP BY Experience_Years
            ORDER BY Experience_Years
            """,

        "Динамика найма по годам": """
            SELECT SUBSTRING(Hire_Date, 1, 4) AS "year", COUNT(*) AS number_of_employees
            FROM Employees
            GROUP BY 1
            ORDER BY 1
            """,

        "Корреляция между рейтингом производительности и зарплатой": """
            SELECT Performance_Rating, AVG(Salary_INR) AS avg_salary
            FROM Employees
            GROUP BY Performance_Rating
            ORDER BY Performance_Rating
            """,

        "Распределение сотрудников по уровням рейтинга производительности": """
            SELECT Performance_Rating, COUNT(*) AS count_of_employers
            FROM Employees
            GROUP BY Performance_Rating
            ORDER BY Performance_Rating
            """,

        "Топ - 3 самых частых должности в каждом отделе": """
            WITH ranked_professions AS (
                SELECT d.name AS department,
                       jt.name AS profession,
                       COUNT(*) AS cnt,
                       RANK() OVER (PARTITION BY d.name ORDER BY COUNT(*) DESC) AS rank
            FROM Employees e
            JOIN Departments d ON e.department_id = d.id
            JOIN Job_Titles jt ON e.job_title_id = jt.id
            GROUP BY d.name, jt.name
            )
            SELECT department,
                   profession,
                   cnt
            FROM ranked_professions
            WHERE rank <= 3
            ORDER BY department, rank;
            """
    }
    # Выполняем все запросы и выводим результаты
    for query_name, query in queries.items():
        print(f"=== {query_name} ===")
        result = execute_query(db_path, query)
        print(result)
        print("\n" + "=" * 50 + "\n")

if __name__ == "__main__":
    main()