# 📊 Product Sales Analysis — Best-Selling Product

A Python and NumPy project to analyze sales data, calculate product-wise quantities sold, and identify the best-selling product from a CSV dataset.

##  Features
- Loads and parses sales data directly from a CSV file using `numpy.genfromtxt`.
- Handles missing (`NaN`) values safely using `np.nansum`.
- Extracts unique product IDs and calculates total quantity sold for each product.
- Identifies the top-performing (best-selling) product using `np.argmax`.

## 📂 Project Structure
```text
product-sales-analysis-best-selling-product/
├── src/
│   └── sales_analysis.py   # Main analysis script
├── sales_data.csv          # Sales dataset
└── README.md               # Project documentation
```

## 🛠️ Technologies Used
- **Python 3**
- **NumPy**

## ⚙️ How to Run

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/md-zihad-coder/product-sales-analysis-best-selling-product.git](https://github.com/md-zihad-coder/product-sales-analysis-best-selling-product.git)
   cd product-sales-analysis-best-selling-product
   ```

2. **Install NumPy** (if not already installed):
   ```bash
   pip install numpy
   ```

3. **Run the script:**
   ```bash
   python src/sales_analysis.py
   ```

## 📈 Sample Output
```text
Best selling product id : <Product_ID>
```

## 👤 Author
- **GitHub:** [@md-zihad-coder](https://github.com/md-zihad-coder)
