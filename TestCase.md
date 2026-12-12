# Test Cases

The program now has four menu options: 1. Summary, 2. Growth and charts, 3. KPI Dashboard, 4. Exit. All outputs below come from running `Final_Code_V2.py`.

## Test Case 1 - Valid data (Summary and Growth)

**Input** (menu choices: 1, 2, 4)

```
Raipur,2020,1000000
Raipur,2024,1100000
Durg,2020,500000
Durg,2024,600000
```

**Expected output:** Total population 1700000, largest city Raipur (1100000), fastest growing city Durg (+20.00%), growth Durg +20.00% and Raipur +10.00%.

**Output (Screenshot)**

![TC1](Screenshot/TeseCase1.png)


## Test Case 2 - Only one year of data

**Input** (menu choices: 1, 2, 3, 4)

```
Raipur,2024,1100000
```

**Expected output:** The summary shows the total and the largest city, then says growth can't be worked out. Option 2 gives the same message. Option 3 opens the dashboard with `N/A` on the Fastest Growing and Average Growth cards (see Test Case 6).

**Output (Screenshot)**

![TC2](Screenshot/TestCase2.png)

## Test Case 3 - Messy data

**Input** (menu choices: 1, 4)

```
Raipur,2020,1000000
Durg,2020,abc
Bhilai,2020,-500
```

**Expected output:** The row with text (`abc`) and the row with a negative population are removed. Only Raipur is left, so the summary shows one city and the one-year message.

**Output (Screenshot)**

![TC3](Screenshot/TestCase3.png)

## Test Case 4 - Summary, growth and charts

**Input** (menu choices: 1, 2, 3, 4)

```
Raipur,2020,1000000
Raipur,2024,1100000
Durg,2020,500000
Durg,2024,600000
```

**Output**

| Text Output | Population Growth | Population Trend |
|-------------|-------------------|------------------|
|![Text](Screenshot/TestCase4.png)|![Bar](Screenshot/TC4_Population_Bar.png)|![Trend](Screenshot/TC4_Population_Trend.png)|

## Test Case 5 - KPI Dashboard

**Input** (menu choice: 3)

```
Raipur,2020,1000000
Raipur,2024,1100000
Durg,2020,500000
Durg,2024,600000
```

**Expected output:** A dashboard titled "Population KPI Dashboard (2020 - 2024)" with five cards: Total Population 1.70 M, Number of Cities 2, Largest City Raipur 1.10 M, Fastest Growing Durg +20.00%, Average Growth +15.00%. It also shows a Top 10 Cities bar chart and a pie chart of population share.

**Output (Screenshot)**

![TC5](Screenshot/TC5_KPI_Dashboard.png)

## Test Case 6 - KPI Dashboard with only one year of data

**Input** (menu choice: 3)

```
Raipur,2024,1100000
```

**Expected output:** The dashboard still opens. The Fastest Growing and Average Growth cards show `N/A` because growth needs two or more years.

**Output (Screenshot)**

![TC6](Screenshot/TC6_KPI_Dashboard_OneYear.png)

## Test Case 7 - Invalid menu option

**Input** (file: the Test Case 1 data, menu choices: 9, 4)

**Expected output:** `Invalid option...! Please enter 1, 2, 3 or 4.` and the menu is shown again. Entering 4 then exits.

**Output (Screenshot)**

![TC7](Screenshot/TestCase7.png)

## Test Case 8 - Missing file

**Input:** a file name that does not exist, such as `nofile.csv`

**Expected output:** `Could not read nofile.csv`, then `No valid data found...!`, and the program ends.

**Output (Screenshot)**

![TC8](Screenshot/TestCase8.png)
