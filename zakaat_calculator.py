import sys
from PyQt6.QtWidgets import QApplication, QWidget, QVBoxLayout, QLabel, QLineEdit, QPushButton

app = QApplication(sys.argv)
window = QWidget()
window.setWindowTitle("Zakaat Calculator")
window.resize(400, 400)

layout = QVBoxLayout()

# Savings
layout.addWidget(QLabel("Savings Amount:"))
savings_entry = QLineEdit()
layout.addWidget(savings_entry)

# Gold/Silver
layout.addWidget(QLabel("Gold/Silver Value:"))
gold_entry = QLineEdit()
layout.addWidget(gold_entry)

# Investments
layout.addWidget(QLabel("Investments Value:"))
investments_entry = QLineEdit()
layout.addWidget(investments_entry)

# Debts
layout.addWidget(QLabel("Debts/Liabilities:"))
debts_entry = QLineEdit()
layout.addWidget(debts_entry)

def calculate_zakaat():
    # Retrieve inputs and convert to floats
    savings = float(savings_entry.text())
    gold = float(gold_entry.text())
    investments = float(investments_entry.text())
    debts = float(debts_entry.text())
    
    # Calculate Net Wealth
    total_wealth = savings + gold + investments
    net_wealth = total_wealth - debts
    
    # Calculate 2.5% Zakaat
    zakaat_due = net_wealth * 0.025
    
    # Format the final output string to neatly display the calculated currency amount
    result_label.setText(f"Net Wealth: ${net_wealth:.2f}\nZakaat Due: ${zakaat_due:.2f}")

calc_btn = QPushButton("Calculate Zakaat")
calc_btn.clicked.connect(calculate_zakaat)
layout.addWidget(calc_btn)

result_label = QLabel("Zakaat Due: $0.00")
layout.addWidget(result_label)

window.setLayout(layout)
window.show()
sys.exit(app.exec())

