import pandas as pd

def get_category_and_label(mark):
    if pd.isna(mark) or mark < 0:
        return None, "Missing / Invalid"
    
    if mark >= 90:
        cat_num = 1
        label   = "Very good performance"
    elif mark >= 70:
        cat_num = 2
        label   = "Good performance"
    elif mark >= 50:
        cat_num = 3
        label   = "Have to improve performance"
    elif mark >= 35:
        cat_num = 4
        label   = "Need more attention (just passed)"
    else:
        cat_num = 5
        label   = "Need more special care (not even passed)"
    
    return cat_num, label

def load_student_data(file_path):
    if file_path.endswith('.csv'):
        df = pd.read_csv(file_path)
    else:
        df = pd.read_excel(file_path, engine='openpyxl')
    
    df.columns = df.columns.str.strip()
    
    
    fixed_columns = ['Student ID', 'Student Name', 'Mobile Number']
    all_cols = list(df.columns)
    
    mark_columns = []
    for col in all_cols:
        if col not in fixed_columns:
            
            if df[col].dtype in ['int64', 'float64'] or col.lower() != 'total':
                mark_columns.append(col)
    
    
    if 'Total' in mark_columns:
        mark_columns.remove('Total')
    
    print(f"Found subjects: {mark_columns}")
    return df, mark_columns


def analyze_subjects(df, mark_columns):
    
    df_long = pd.melt(
        df,
        id_vars=['Student ID', 'Student Name', 'Mobile Number'],
        value_vars=mark_columns,
        var_name='Subject',
        value_name='Mark'
    )
    
    
    df_long['Category Number'], df_long['Category Label'] = zip(
        *df_long['Mark'].apply(get_category_and_label)
    )
    
    
    feedback_dict = {
        1: "Excellent! Keep up the outstanding performance.",
        2: "Good work. Consistent effort will take you higher.",
        3: "Needs improvement. Focus on weak areas.",
        4: "Just passed – regular practice and guidance needed.",
        5: "Critical – immediate help and extra classes recommended."
    }
    
    df_long['Feedback'] = df_long['Category Number'].map(feedback_dict)
    

    df_long = df_long.sort_values(['Student ID', 'Subject'])
    
    return df_long


def save_report(df_result, output_file="output_report.csv"):
    df_result.to_csv(output_file, index=False)
    print(f"\nReport saved successfully → {output_file}")


if __name__ == "__main__":
    print("=== SAAS - Student Assessment Analysing System ===\n")
    
    
    input_file = "sample_input.xlsx"
    
    
    df, subjects = load_student_data(input_file)
    
    
    result = analyze_subjects(df, subjects)
    
    
    print("\nPreview of first 10 rows:")
    print(result.head(10))
    

    save_report(result)
    
    print("\nDone! Open 'output_report.csv' in Excel to see full report.")