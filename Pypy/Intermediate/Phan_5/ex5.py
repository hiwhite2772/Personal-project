class Category:
    def __init__(self, name):
        self.name = name
        self.ledger = []

    def deposit(self, amount, description=""):
        self.ledger.append({"amount": amount, "description": description})

    def get_balance(self):
        total = 0
        for item in self.ledger:
            total += item["amount"]
        return total

    def check_funds(self, amount):
        balance = self.get_balance()
        if amount > balance:
            return False
        return True

    def withdraw(self, amount, description=""):
        if self.check_funds(amount):
            self.ledger.append({"amount": -amount, "description": description})
            return True
        return False

    def transfer(self, amount, category):
        if self.withdraw(amount, f"Transfer to {category.name}"):
            category.deposit(amount, f"Transfer from {self.name}")
            return True
        return False

    def __str__(self):
        lines = [self.name.center(30, "*")]
        for entry in self.ledger:
            desc = str(entry["description"])[:23].ljust(23)
            amt = f"{entry['amount']:.2f}"[:7].rjust(7)
            lines.append(desc + amt)
        lines.append(f"Total: {self.get_balance():.2f}")
        return "\n".join(lines)


def create_spend_chart(categories):
    
    spent = [
        sum(
            round(-entry["amount"] * 100) 
            for entry in cat.ledger 
            if entry["amount"] < 0
        )
        for cat in categories
    ]
        
    total = sum(spent)
    pcts = []
    for amount in spent:
        if total == 0:
            p = 0
        else:
            percentage = amount * 100 // total
            p = percentage // 10 * 10
        pcts.append(p)
    lines = ["Percentage spent by category"]
    for level in range(100, -1, -10):
        row = f"{level:>3}| "
        for p in pcts:
            if p >= level:
                row += "o  "
            else:
                row += "   "
        lines.append(row)
    lines.append("    " + "-" * (len(categories) * 3 + 1))

    max_len = max((len(cat.name) for cat in categories), default=0)
    for i in range(max_len):
        row = "     "
        for cat in categories:
            if i < len(cat.name):
                row += cat.name[i] + "  "
            else:
                row += "   "
        lines.append(row)
    return "\n".join(lines)

if __name__ == "__main__":
    food = Category("Food")
    clothing = Category("Clothing")
    auto = Category("Auto")

    food.deposit(100)
    food.withdraw(10)
    food.transfer(5, clothing)

    clothing.deposit(100)
    auto.deposit(100)
    auto.withdraw(5)

    print(food)
    print()
    
    print(clothing)
    print()
    
    print(auto)
    print()
    
    print(create_spend_chart([food, clothing, auto]))