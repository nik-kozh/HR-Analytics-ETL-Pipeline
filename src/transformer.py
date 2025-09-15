import pandas as pd

def load_and_clean_data(filepath: str) -> pd.DataFrame:
    """Загрузка и первичная обработка данных"""
    df = pd.read_csv(filepath)
    df.drop(columns='Unnamed: 0', inplace=True)

    # Разбивает Location на Country и City
    location_split = df["Location"].str.split(', ', n=1, expand=True)
    df["City"] = location_split[0]
    df["Country"] = location_split[1]

    return df

def create_df_departments(df: pd.DataFrame) -> pd.DataFrame:
    """Создание таблицы отделов"""
    sr_departments = df["Department"].unique()
    df_departments = pd.DataFrame({
        'id': range(1, len(sr_departments) + 1),
        'name': sr_departments
    })
    return df_departments


def create_df_job_titles(df: pd.DataFrame) -> pd.DataFrame:
    """Создание таблицы профессий"""
    sr_job = df["Job_Title"].unique()
    df_job_titles = pd.DataFrame({
        "id": range(1, len(sr_job) + 1),
        "name": sr_job
    })
    return df_job_titles


def create_df_locations(df: pd.DataFrame) -> pd.DataFrame:
    """Создание таблицы места работы"""
    df_locations = df[['City', 'Country']].drop_duplicates().reset_index(drop=True)
    df_locations["id"] = range(1, len(df_locations) + 1)
    return df_locations


def create_df_statuses(df: pd.DataFrame) -> pd.DataFrame:
    """Создание таблицы рабочего статуса"""
    sr_statuses = df["Status"].unique()
    df_statuses = pd.DataFrame({
        "id": range(1, len(sr_statuses) + 1),
        "name": sr_statuses
    })
    return df_statuses


def create_df_work_modes(df: pd.DataFrame) -> pd.DataFrame:
    """Создание таблицы режима работы"""
    sr_modes = df["Work_Mode"].unique()
    df_work_modes = pd.DataFrame({
        "id": range(1, len(sr_modes) + 1),
        "name": sr_modes
    })
    return df_work_modes


def create_df_employees(df: pd.DataFrame, df_departments, df_job_titles, df_locations, df_statuses, df_work_modes) -> pd.DataFrame:
    """Создание основной таблицы сотрудников"""
    df_emloyees = df.copy()

    # Добавляем department_id
    df_emloyees = df_emloyees.rename(columns={"Department": "name"})
    df_employees = df_emloyees.merge(df_departments, on="name", how="left")
    df_employees = df_employees.drop(columns=["name"])
    df_employees = df_employees.rename(columns={"id": "department_id"})

    # Добавляем job_title_id
    df_employees = df_employees.rename(columns={"Job_Title": "name"})
    df_employees = df_employees.merge(df_job_titles, on="name", how="left")
    df_employees = df_employees.drop(columns=["name"])
    df_employees = df_employees.rename(columns={"id": "job_title_id"})

    # Добавляем location_id
    df_employees = df_employees.merge(df_locations, on=["City", "Country"], how="left")
    df_employees = df_employees.drop(columns=["Location", "City", "Country"])
    df_employees = df_employees.rename(columns={"id": "location_id"})

    # Добавляем status_id
    df_employees = df_employees.rename(columns={"Status": "name"})
    df_employees = df_employees.merge(df_statuses, on="name", how="left")
    df_employees = df_employees.drop(columns=["name"])
    df_employees = df_employees.rename(columns={"id": "status_id"})

    # Добавляем work_mode_id
    df_employees = df_employees.rename(columns={"Work_Mode": "name"})
    df_employees = df_employees.merge(df_work_modes, on="name", how="left")
    df_employees = df_employees.drop(columns=["name"])
    df_employees = df_employees.rename(columns={"id": "work_mode_id"})

    # Задаем правильный тип данных для даты
    df_employees["Hire_Date"] = pd.to_datetime(df_employees["Hire_Date"])

    final_columns = [
        'Employee_ID', 'Full_Name', 'Hire_Date', 'Performance_Rating',
        'Experience_Years', 'Salary_INR', 'department_id', 'job_title_id',
        'location_id', 'status_id', 'work_mode_id'
    ]

    return df_employees[final_columns]