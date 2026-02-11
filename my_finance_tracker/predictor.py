from sklearn.linear_model import LinearRegression
import numpy as np
import pandas as pd
import random
from random import randint
from datetime import datetime, timedelta
class ExpensePredictor:
    def __init__(self, dataframe):
        self.df = dataframe
    def prepare_data(self):
        mask = self.df["Сумма"]<0
        expenses = self.df[mask]
        expenses['Месяц'] = expenses['Дата'].str[0:7]
        expenses_by_month = expenses.groupby("Месяц")["Сумма"].sum().abs()
        months = list(expenses_by_month.index) 
        x = list(range(1, len(months) + 1))
        y = expenses_by_month.tolist()
        return x, y, months
    def predict_next_month(self):
        x, y, months = self.prepare_data()
        if len(y)<2:
            print("Недостаточно данных для прогноза (нужно минимум 2 месяца).")
            print(f"Месяцы: {months}")
            print(f"Суммы: {y}")
            return None
        model = LinearRegression()
        X = [[value] for value in x]
        model.fit(X, y)       
        next_x = len(x) + 1  
        next_x_formatted = [[next_x]]
        prediction = model.predict(next_x_formatted)[0]
        print("\n" + "="*50)
        print("📊 ПРОГНОЗ РАСХОДОВ НА СЛЕДУЮЩИЙ МЕСЯЦ")
        print("="*50)
        print(f"На основе данных за {len(months)} месяцев:")            
        for i, (month, amount) in enumerate(zip(months, y), 1):
            print(f"  Месяц {i} ({month}): {amount:,.2f} руб")            
        print(f"\n📈 Прогноз на следующий месяц:")
        print(f"  Ожидаемые расходы: {prediction:,.2f} руб")
        print("="*50)        
        return prediction
    def save_prediction_to_file(self, prediction, filename="прогноз.txt"):
        with open(filename, 'w', encoding='utf-8') as f:
            f.write(f"Прогноз расходов на следующий месяц: {prediction:,.2f} руб\n")
            f.write(f"Дата прогноза: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        print(f"✅ Прогноз сохранён в файл '{filename}'")
    def add_test_data_for_prediction(self, num_months=6):    
        print("Добавляем тестовые данные для прогноза...")        
        # Создаём список для новых транзакций
        new_transactions = []        
        categories = ["Продукты", "Транспорт", "Кафе", "Кино"]        
        for month_offset in range(num_months):
            # Дата: month_offset=0 (текущий месяц), 1 (прошлый месяц) и т.д.
            base_date = datetime.now() - timedelta(days=30 * month_offset)            
            # 3-5 транзакций в месяц
            num_transactions = random.randint(3, 5)            
            for i in range(num_transactions):
                amount = -random.randint(1000, 5000)  # Отрицательная сумма (расход)
                category = random.choice(categories)                
                # Случайный день месяца (1-28 чтобы избежать ошибок с февралём)
                day = random.randint(1, 28)
                transaction_date = base_date.replace(day=day)                
                # Форматируем дату как у вас
                formatted_date = transaction_date.strftime('%Y-%m-%d')                
                # Создаём транзакцию в том же формате, что и у вас
                transaction = {
                    "Дата": formatted_date,
                    "Сумма": amount,
                    "Категория": category,
                    "Описание": f"Тест M{month_offset+1}-T{i+1}"
                }                
                new_transactions.append(transaction)        
        # Создаём DataFrame из списка транзакций
        test_df = pd.DataFrame(new_transactions)        
        # Добавляем к существующим данным
        if self.df.empty:
            self.df = test_df
        else:
            self.df = pd.concat([self.df, test_df], ignore_index=True)        
        print(f"✅ Добавлено {len(new_transactions)} тестовых транзакций")
        return len(new_transactions)



