# Week 5 Documentation

## 1. Problem Analysis

### 1.1 Define the problem statement
Create a Python program for a small café to calculate a customer's total bill based on the quantity of coffee, tea, and sandwiches ordered. The program should display a receipt with the customer's order and total amount.

### 1.2 What are the inputs?
- Customer name
- Coffee quantity
- Tea quantity
- Sandwich quantity

### 1.3 What are the outputs?
- Customer name
- Coffee quantity
- Tea quantity
- Sandwich quantity
- Total bill (RM)

### 1.4 What would be the typical process flow?
1. Enter the customer name.
2. Enter the quantity of coffee.
3. Enter the quantity of tea.
4. Enter the quantity of sandwiches.
5. Calculate the total bill.
6. Display the receipt.

### 1.5 What are the constraints?
- Quantities must be whole numbers.
- Quantities cannot be negative.
- Item prices are fixed:
  - Coffee = RM8.50
  - Tea = RM6.00
  - Sandwich = RM12.00

---

## 2. Problem Decomposition

The problem can be divided into smaller tasks:
1. Get customer information.
2. Get the quantity of each item.
3. Calculate the total bill.
4. Display the receipt.

---

## 3. Pseudocode

```
START

Input customer name
Input coffee quantity
Input tea quantity
Input sandwich quantity

Calculate total = (coffee × 8.5) + (tea × 6) + (sandwich × 12)

Display customer name
Display coffee quantity
Display tea quantity
Display sandwich quantity
Display total bill

END
```