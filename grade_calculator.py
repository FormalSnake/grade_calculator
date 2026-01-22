def calculate_final_grades(theory_data, practical_data):
    # Cross-match students and compute weighted scores
    # Theory: 30%, Practical: 70%
    
    for t_student in theory_data:
        name = t_student[0]
        t_score = t_student[1]
        
        for p_student in practical_data:
            p_name = p_student[0]
            
            if p_name == name:
                p_score = p_student[1]
                final_score = (0.3 * t_score) + (0.7 * p_score)
                print(f"Student: {name} | Final Score: {round(final_score, 2)}")

# Data Sets
theory_scores = [
    ("Pablo", 5),
    ("Maria", 8),
    ("Paco", 3),
    ("Marta", 2)
]

practical_scores = [
    ("Maria", 5),
    ("Pablo", 5),
    ("Marta", 7),
    ("Paco", 3)
]

if __name__ == "__main__":
    calculate_final_grades(theory_scores, practical_scores)
