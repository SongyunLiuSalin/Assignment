import pandas as pd

data = {
    'Month': ['January', 'February', 'March', 'April', 'May', 'June'],
    'Revenue': [80000, 85000, 82000, 95000, 110000, 130000],
    'Products_Sold': [400, 420, 410, 450, 500, 550]
}

df = pd.DataFrame(data)

#A1: Calculate the total sales revenue for the six months. 
total_revenue = df['Revenue'].sum()
print("Total Sales Revenue:", total_revenue)

#A2: Calculate the average monthly revenue.
average_revenue = df['Revenue'].mean()
print("Average Monthly Revenue:", average_revenue)

#A3: Identify the month with the highest sales revenue. 
max_revenue_month = df.loc[df['Revenue'].idxmax(), 'Month']
print("Month with Highest Sales Revenue:", max_revenue_month)

#A4：Identify the month with the lowest sales revenue. 
min_revenue_month = df.loc[df['Revenue'].idxmin(), 'Month']
print("Month with Lowest Sales Revenue:", min_revenue_month)

#A5: Calculate the total number of products sold. 
total_products_sold = df['Products_Sold'].sum()
print("Total Products Sold:", total_products_sold)

#A6: Calculate the average revenue per product for each month. 
df['Average_Revenue_Per_Product'] = df['Revenue'] / df['Products_Sold']
print("Average Revenue Per Product for Each Month:")
print(df[['Month', 'Average_Revenue_Per_Product']])

#A7: Calculate the percentage increase in revenue from January to June. 
january_revenue = df.loc[df['Month'] == 'January', 'Revenue'].iloc[0]
june_revenue = df.loc[df['Month'] == 'June', 'Revenue'].iloc[0]
percentage_increase = ((june_revenue - january_revenue) / january_revenue) * 100
print("Percentage Increase in Revenue from January to June:", percentage_increase)  

#B1: Did revenue increase consistently every month? 
df['Revenue_Change'] = df['Revenue'].diff()
print(df[['Month', 'Revenue', 'Revenue_Change']])
#No, revenue did not increase consistently every month. Revenue increased from January to February, but decreased in March. After March, revenue increased continuously until June.

#B2: Which month experienced a decline in revenue compared with the previous month? 
decline_months = df.loc[df['Revenue_Change'] < 0, 'Month'].tolist()
print("Months with Decline in Revenue Compared to Previous Month:", decline_months) 

#B3: How much did revenue change between February and March, in dollars and as a percentage? 
february_revenue = df.loc[df['Month'] == 'February', 'Revenue'].iloc[0]
march_revenue = df.loc[df['Month'] == 'March', 'Revenue'].iloc[0]
dollar_change = march_revenue - february_revenue
percentage_change = (dollar_change / february_revenue) * 100
print("Revenue Change between February and March:")
print("Dollar Change:", dollar_change)
print("Percentage Change:", percentage_change)

#B4: Did the number of products sold increase between January and June? 
january_products = df.loc[df['Month'] == 'January', 'Products_Sold'].iloc[0]
june_products = df.loc[df['Month'] == 'June', 'Products_Sold'].iloc[0]
products_change = june_products - january_products
print("Change in Products Sold between January and June:", products_change)

#B5: Did average revenue per product increase between January and June? 
january_avg_revenue = df.loc[
    df['Month'] == 'January',
    'Average_Revenue_Per_Product'
].iloc[0]

june_avg_revenue = df.loc[
    df['Month'] == 'June',
    'Average_Revenue_Per_Product'
].iloc[0]

average_revenue_change = june_avg_revenue - january_avg_revenue

percentage_increase = (
    average_revenue_change / january_avg_revenue
) * 100

print("January Average Revenue:", january_avg_revenue)
print("June Average Revenue:", june_avg_revenue)
print("Average Revenue Change:", average_revenue_change)
print("Percentage Increase:", percentage_increase, "%")
#Yes, average revenue per product increased between January and June. It increased from NZD 200.00 in January to NZD 236.36 in June, representing an increase of NZD 36.36 (approximately 18.18%).

'''
C1: Identify three key findings about the company's sales performance. 
1. Revenue increased significantly from NZD 80,000 in January to NZD 130,000 in June, representing an increase of 62.5%.
2. The number of products sold increased from 400 in January to 550 in June, showing that the company sold more products over time.
3. Average revenue per product increased from NZD 200 in January to NZD 236.36 in June, representing an increase of approximately 18.18%.

C2: Explain whether revenue growth appears to be associated with increasing sales volume, increasing average revenue per product, or both. 
Revenue growth appears to be associated with both increasing sales volume and increasing average revenue per product.
The number of products sold increased by 37.5%, while average revenue per product increased by approximately 18.18%. Both factors contributed to the total revenue growth of 62.5% between January and June.

C3: Recommend two actions the company could take to improve its sales performance. 
1.Increase Sales Volume: The company could implement marketing campaigns, promotions, or discounts to attract more customers and increase the number of products sold. This could help boost overall revenue.
2.Optimize Pricing Strategy: The company could analyze its pricing strategy to ensure that it is maximizing revenue per product. This could involve adjusting prices based on market demand, competitor pricing, or customer feedback to increase average revenue per product.
'''
