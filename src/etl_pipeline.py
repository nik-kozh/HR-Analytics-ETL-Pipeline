import sqlite3

from transformer import *


def main():
    print("Загрузка данных...")
    df = load_and_clean_data("../data/raw/HR_Data_MNC_Data Science Lovers.csv")

    print("Создание таблиц...")
    df_departments = create_df_departments(df)
    df_job_titles = create_df_job_titles(df)
    df_locations = create_df_locations(df)
    df_work_modes = create_df_work_modes(df)
    df_statuses = create_df_statuses(df)
    df_employees = create_df_employees(df, df_departments, df_job_titles, df_locations, df_statuses, df_work_modes)

    print("Загрузка в базу данных")
    with sqlite3.connect("../data/processed/hr_database.db") as conn:
        # Загружаем таблицы
        df_departments.to_sql("Departments", conn, index=False, if_exists="replace")
        df_job_titles.to_sql("Job_Titles", conn, index=False, if_exists="replace")
        df_locations.to_sql("Locations", conn, index=False, if_exists="replace")
        df_statuses.to_sql("Statuses", conn, index=False, if_exists="replace")
        df_work_modes.to_sql("Work_Modes", conn, index=False, if_exists="replace")
        df_employees.to_sql("Employees", conn, index=False, if_exists="replace")

    print("База данных успешно создана!")


if __name__ == "__main__":
    main()
