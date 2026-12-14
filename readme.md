### 2. Project 02 (`Project-02-Visualization/README.md`)

```markdown
# Project 02: Data Visualization with Matplotlib & Seaborn

**Intern:** Abhijeet Kumar Prajapati  
**Program:** Virtual Internship – Data Science & AI (InternCircle)  

## Objective
Create clear, publication-ready visual analytics charts using Matplotlib and Seaborn to explore morphological relationships across penguin species.

## Charts & Visuals Created (`visualization_dashboard.png`)
1. **Bar Chart:** Compares average body mass (`body_mass_g`) across species (`Adelie`, `Chinstrap`, `Gentoo`) segmented by sex.
2. **Scatter Plot:** Visualizes the relationship between flipper length (`flipper_length_mm`) and body mass across species.
3. **Box Plot:** Displays bill length (`bill_length_mm`) distribution, median, and quartiles for each species.
4. **Correlation Heatmap:** Highlights pairwise numerical correlations across all physical measurements using a custom `coolwarm` palette.

## Key Insights
- **Strong Positive Correlation:** Flipper length and body mass show a strong positive correlation (`r ≈ 0.87`), clearly separating Gentoo penguins from Adelie and Chinstrap species.
- **Sexual Dimorphism:** Across all three species, male penguins consistently exhibit higher average body mass than females.

## How to Run
```bash
pip install matplotlib seaborn
python data_visualization.py