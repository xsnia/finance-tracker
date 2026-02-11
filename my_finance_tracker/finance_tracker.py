import pandas as pd
from datetime import datetime, timedelta
import os
import random
class FinanceTracker:
    def __init__(self):
        self.df = pd.DataFrame(columns = ["Дата", "Сумма", "Категория", 'Описание'])
        print("Финансовый трекер создан")


    def add_transaction(self, amount, category, description = ""): 
        current_date = datetime.now().strftime('%Y-%m-%d')
        new_data = pd.DataFrame({"Дата": current_date, "Сумма": amount , "Категория": category, "Описание": description}, index = [0])
        self.df = pd.concat([self.df, new_data], ignore_index = True)
        print(f"Добавлено: {amount} руб, категория {category}, {description}")


    def generate_transactions(self, transactions):
        incomes = ["Зарплата", "Фриланс", "Подарок"]
        espenses = ["Продукты", "Транспорт", "Красота и уход", "Развлечения"]
        data = []
        for i in range(transactions):
            if random.random() <= 0.3:
                category = random.choice(incomes)
                amount = random.randint(500, 5000)
            else:
                category = random.choice(espenses)
                amount = random.randint(-5000, -500) 
            description = f"Транзакция {i+1}"
            date = (datetime.now() - timedelta(days = random.randint(0,30))).strftime("%Y-%m-%d")
            data.append([date, amount, category, description])
        self.df = pd.DataFrame(data, columns = ["Дата", "Сумма", "Категория", 'Описание'])
        print(f"Сгенерировано {len(self.df)} транзакций. ")


    def load_from_file(self, filename): 
        if os.path.exists(filename):
            self.df = pd.read_csv(filename)
            print(f"Загружено {len(self.df)} транзакций из файла")
        else:
            print(f"Файл '{filename}' не найден")

    
    def save_to_file(self, filename): 
        self.df.to_csv(filename, index=False)
        print(f"Сохранено {len(self.df)} транзакций в файл")

        
    def show_transactions(self): 
        if self.df.empty:
            print("Нет транзакций")
        else:
            print(f"\nТранзакций: {len(self.df)}")
            print(self.df.to_string(index=False))  
    def get_balance(self):
        return self.df['Сумма'].sum()

    '''def get_incomes_by_category(self): (Мое гениальное решение через цикл for)
        summ = 0
        for i in range(len(self.df['Сумма'])):
            if self.df['Сумма'][i] > 0:
                summ = summ + self.df['Сумма'][i]
        print(f"Сумма доходов: {summ}")'''
    
    def get_incomes_by_category(self):
        income_df = self.df[self.df['Сумма'] > 0]
        if income_df.empty:
            return pd.Series()  
        return income_df.groupby('Категория')['Сумма'].sum()
    
    def get_expenses_by_category(self):
        expense_df = self.df[self.df['Сумма'] < 0]
        if expense_df.empty:
            return pd.Series()  
        return expense_df.groupby('Категория')['Сумма'].sum()
    

    def get_statistics_report(self):
        lines_report = []
        lines_report.append("=" * 50)
        lines_report.append("ФИНАНСОВЫЙ ОТЧЁТ".center(50))  # Центрирование
        lines_report.append("=" * 50)
        lines_report.append(f"Дата формирования: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        lines_report.append("")  # Пустая строка
        total_balance = self.get_balance()
        incomes = self.get_incomes_by_category()
        expenses = self.get_expenses_by_category()
        lines_report.append(f"Текущий общий баланс: {total_balance} ")
        if incomes.empty:
            lines_report.append("\nНет данных о доходах.")
        else:
            incomes.index.name = None
            lines_report.append(f"\nДоходы по категориям: \n{incomes.to_string()}")
            lines_report.append(f"\nОбщая сумма доходов: {incomes.sum()}")        
        if expenses.empty:
            lines_report.append("\nНет данных о расходах.")
        else:
            expenses.index.name = None
            lines_report.append(f"\nРасходы по категориям: \n{expenses.to_string()}")
            lines_report.append(f"\nОбщая сумма расходов: {expenses.sum()} ")
        return "\n".join(lines_report)
            
           
    def show_statistics(self):
        print(self.get_statistics_report())


    def search_by_category(self, category):
        mask = self.df["Категория"] == category
        result = self.df[mask]
        if result.empty:
            print(f"Категория '{category}' не найдена.")
        else:
            print(f"Найдено {len(result)} транзакций категории '{category}':")
            print(result.to_string(index=False))
    
    

    def search_by_description(self, keyword):
        mask = self.df["Описание"].str.contains(keyword, case=False, na=False)
        result = self.df[mask]
        if result.empty:
            print(f"Транзакций, содержащих  '{keyword}' в описании не найдено.")
        else:
            print(f"Найдено {len(result)} транзакций:")
            print(result.to_string(index=False))
    

    def get_transactions_by_date_range(self, start_date, end_date):
        mask1 = self.df["Дата"] >= start_date
        mask2 = self.df["Дата"] <= end_date
        result = self.df[mask1 & mask2]
        if result.empty:
            print(f"Транзакций, в промежутке  {start_date, end_date} не найдено.")
        else:
            print(f"Найдено {len(result)} транзакций:")
            print(result.to_string(index=False))

    def export_statistics_to_file(self, filename):
        report_text = self.get_statistics_report()
        with open(filename, 'w', encoding='utf8') as f:
            f.write(report_text)
        print(f"\nОтчёт сформирован и сохранен в {filename}.")



    



        
        







