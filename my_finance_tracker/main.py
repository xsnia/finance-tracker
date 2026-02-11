import os
from finance_tracker import FinanceTracker
from visualizer import FinanceVisualizer
from predictor import ExpensePredictor
def statistics_menu(tracker):
    while True:
        print("\n" + "="*50)
        print("СТАТИСТИКА".center(50))
        print("="*50)
        print("1 - Показать отчёт")
        print("2 - Экспорт отчёта в файл")
        print("0 - Назад в главное меню")
        print("-"*50)
        
        choice = input("Выберите действие: ")
        
        if choice == "" or not choice.isdigit():
            print("❌ Ошибка: введите число!")
            continue
        
        choice = int(choice)
        
        if choice == 0:
            break
        elif choice == 1:
            tracker.show_statistics()
        elif choice == 2:
            filename = input("Введите имя файла для сохранения: ")
            if not filename.endswith('.txt'):
                filename += '.txt'
            tracker.export_statistics_to_file(filename)
        else:
            print("❌ Ошибка: выберите пункт от 0 до 2!")

def transactions_menu(tracker):
    """Меню работы с транзакциями"""
    while True:
        print("\n" + "="*50)
        print("ТРАНЗАКЦИИ".center(50))
        print("="*50)
        print("1 - Добавить доход")
        print("2 - Добавить расход")
        print("3 - Показать все транзакции")
        print("4 - Поиск по категории")
        print("5 - Поиск по описанию")
        print("6 - Сгенерировать тестовые транзакции")
        print("0 - Назад в главное меню")
        print("-"*50)
        
        choice = input("Выберите действие: ")
        
        if choice == "" or not choice.isdigit():
            print("❌ Ошибка: введите число!")
            continue
        
        choice = int(choice)
        
        if choice == 0:
            break
            
        elif choice == 1:  # ДОБАВИТЬ ДОХОД
            print("\n--- ДОБАВЛЕНИЕ ДОХОДА ---")
            try:
                amount = float(input("Сумма: "))
                if amount < 0:
                    print("❌ Сумма дохода должна быть положительной!")
                    continue
                category = input("Категория: ")
                description = input("Описание (необязательно): ")
                tracker.add_transaction(amount, category, description)
                print("✅ Доход добавлен!")
            except ValueError:
                print("❌ Ошибка: сумма должна быть числом!")
                
        elif choice == 2:  # ДОБАВИТЬ РАСХОД
            print("\n--- ДОБАВЛЕНИЕ РАСХОДА ---")
            try:
                amount = float(input("Сумма: "))
                if amount > 0:
                    amount = -amount  
                elif amount == 0:
                    print("❌ Сумма не может быть нулевой!")
                    continue
                category = input("Категория: ")
                description = input("Описание (необязательно): ")
                tracker.add_transaction(amount, category, description)
                print("✅ Расход добавлен!")
            except ValueError:
                print("❌ Ошибка: сумма должна быть числом!")
                
        elif choice == 3:  # ПОКАЗАТЬ ВСЕ ТРАНЗАКЦИИ
            tracker.show_transactions()
            
        elif choice == 4:  # ПОИСК ПО КАТЕГОРИИ
            print("\n--- ПОИСК ПО КАТЕГОРИИ ---")
            category = input("Введите категорию: ")
            tracker.search_by_category(category)
            
        elif choice == 5:  # ПОИСК ПО ОПИСАНИЮ
            print("\n--- ПОИСК ПО ОПИСАНИЮ ---")
            keyword = input("Введите ключевое слово: ")
            tracker.search_by_description(keyword)
            
        elif choice == 6:  # ГЕНЕРАЦИЯ ТРАНЗАКЦИЙ
            print("\n🔄 ГЕНЕРАЦИЯ ТЕСТОВЫХ ТРАНЗАКЦИЙ")
            print("-"*50)            
            try:
                count = input("Сколько транзакций сгенерировать? (по умолчанию 20): ")
                if count == "":
                    count = 20
                else:
                    count = int(count)
                    if count <= 0:
                        print("❌ Ошибка: число должно быть положительным!")
                        continue
            except ValueError:
                print("❌ Ошибка: введите целое число!")
                continue            
            tracker.generate_transactions(count)
            print(f"✅ Сгенерировано {count} транзакций!")            
            show = input("Показать сгенерированные транзакции? (д/н): ")
            if show.lower() in ['д', 'да', 'y', 'yes']:
                print(tracker.df.tail(count).to_string(index=False))                
        else:
            print("❌ Ошибка: выберите пункт от 0 до 6!")
def visualization_menu(visualizer, tracker):
    while True:
        print("\n" + "="*50)
        print("ВИЗУАЛИЗАЦИЯ И ПРОГНОЗЫ".center(50)) 
        print("="*50)
        print("1 - Круговая диаграмма расходов")
        print("2 - Прогноз расходов на следующий месяц")
        print("0 - Назад в главное меню")
        print("-"*50)
        
        choice = input("Выберите действие: ")
        
        if choice == "" or not choice.isdigit():
            print("❌ Ошибка: введите число!")
            continue
        
        choice = int(choice)
        
        if choice == 0:
            break
        elif choice == 1:
            visualizer.plot_expenses_pie()
        elif choice == 2:  # ДОБАВИЛИ
            print("\n📊 ЗАПУСК ПРОГНОЗА РАСХОДОВ")
            print("-"*50)
            predictor = ExpensePredictor(tracker.df)
            prediction = predictor.predict_next_month()
            if prediction is not None:
                save = input("\nСохранить прогноз в файл? (д/н): ")
                if save.lower() in ['д', 'да', 'y', 'yes']:
                        predictor.save_prediction_to_file(prediction)            
            input("\nНажмите Enter, чтобы продолжить...")              
        else:
            print("❌ Ошибка: выберите пункт от 0 до 2!")

def main():
    tracker = FinanceTracker()
    filename = "my_transactions.csv"
    
    if os.path.exists(filename):
        tracker.load_from_file(filename)
    else:
        tracker.generate_transactions(20)
        tracker.save_to_file(filename)
    
    visualizer = FinanceVisualizer(tracker.df)
    
    while True:
        print("\n" + "="*50)
        print("ГЛАВНОЕ МЕНЮ".center(50))
        print("="*50)
        print("1 - Работа с транзакциями")
        print("2 - Просмотр статистики")
        print("3 - Визуализация и прогноз")
        print("0 - Выход")
        print("-"*50)
        
        choice = input("Выберите действие: ")
        
        if choice == "":
            print("❌ Ошибка: введите число!")
            continue
        
        if not choice.isdigit():
            print("❌ Ошибка: введите число от 0 до 3!")
            continue
        
        choice = int(choice)
        
        if choice == 0:
            print("\n👋 До свидания!")
            tracker.save_to_file(filename)
            break
        elif choice == 1:
            transactions_menu(tracker)
        elif choice == 2:
            statistics_menu(tracker)
        elif choice == 3:
            visualization_menu(visualizer, tracker)
        else:
            print("❌ Ошибка: выберите пункт от 0 до 3!")

if __name__ == "__main__":
    main()