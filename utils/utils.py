import numpy as np

def simulations(current_month, time_horizon, cash_at_hand, income, fixed_expenses, random_expenses, emergency_fund, cost_of_goal):
    
    current_cash = cash_at_hand
    seasonal_multiplier = [1.0, 1.0, 1.1, 1.0, 1.2, 1.1, 1.3, 1.2, 1.0, 1.1, 1.4, 1.5]
    month_counter = current_month
    
    for month in range(time_horizon):
        # Apply seasonality to VARIABLE expenses, not fixed
        current_multiplier = seasonal_multiplier[(month_counter - 1) % 12]
        
        # Generate base random expenses
        base_random_expenses = sum(random_expenses_processing(random_expenses))
        
        # Apply seasonal multiplier to variable expenses
        seasonal_random_expenses = base_random_expenses * current_multiplier
        
        # Fixed expenses stay the same
        monthly_cash_flow = income - fixed_expenses - seasonal_random_expenses
        current_cash += monthly_cash_flow
        
        month_counter += 1  # Move to next month
    # Only use money ABOVE emergency fund for goal
    available_for_goal = max(0, current_cash - emergency_fund)
    
    if available_for_goal >= cost_of_goal:
        goal_achieved = 1
        cash_after_goal = current_cash - cost_of_goal  # Total cash after buying goal
    else:
        goal_achieved = 0
        cash_after_goal = current_cash
    

    return [current_cash, goal_achieved, cash_after_goal]

def random_expenses_processing(random_expenses):
    expenses = []
    for expense in random_expenses:
        mean = random_expenses[expense]['mean']
        std = random_expenses[expense]['std']
        r_expense = int(np.random.normal(mean, std, 1)[0])
        print(f'random_expense {expense}: {r_expense}')
        expenses.append(r_expense)
    
    return expenses