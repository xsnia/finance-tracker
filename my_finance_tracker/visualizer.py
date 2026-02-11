import matplotlib.pyplot as plt
import pandas as pd
from datetime import datetime
import numpy as np
class FinanceVisualizer:
    def __init__(self, dataframe):
        self.df = dataframe
    def plot_expenses_pie(self): 
        mask = self.df["Сумма"] < 0
        expenses = self.df[mask]
        if expenses.empty:
            print("Нет расходов для отображения.")
        else:
            expenses_group = expenses.groupby("Категория")["Сумма"].sum().abs()
            sizes = expenses_group.values
            labels = expenses_group.index
            fig, ax = plt.subplots(figsize=(8, 8))
            ax.pie(sizes, labels=labels, autopct='%1.1f%%')
            ax.set_title('Мои расходы за месяц')
            plt.show()


    