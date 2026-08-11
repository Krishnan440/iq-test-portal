import streamlit as st
import mysql.connector
import matplotlib.pyplot as plt

# 1. SETUP WEB PAGE LAYOUT
st.set_page_config(page_title="IQ Test Dashboard", page_icon="🧠", layout="centered")
st.title("🧠 Class 12 IQ Testing Portal")
st.write("A computer science project using Python Web, MySQL Database, and File Handling.")

# 2. CONNECT TO MYSQL DATABASE
# (Make sure to change the password to match your school lab's database)
def get_db_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="password",  
        database="IQ_Test_DB"
    )

# 3. SIDEBAR NAVIGATION
st.sidebar.header("🧭 Navigation")
choice = st.sidebar.radio("Go to:", ["1. Start New IQ Test", "2. View All SQL Records", "3. Read Past Text Logs"])

# ==========================================
# CHOICE 1: START NEW IQ TEST
# ==========================================
if choice == "1. Start New IQ Test":
    st.subheader("📝 Live Examination Module")
    
    # Use a Streamlit web form to collect all inputs at once
    with st.form("iq_form"):
        name = st.text_input("Enter Candidate Name:", value="Guest Student")
        
        st.write("---")
        st.markdown("**Q1. Which number comes next in the series: 2, 4, 8, 16, ...?**")
        ans1 = st.radio("Select Q1 Answer:", ["A. 20", "B. 32", "C. 24", "D. 40"], index=0)
        
        st.markdown("**Q2. 'Book' is to 'Reading' as 'Fork' is to ________.**")
        ans2 = st.radio("Select Q2 Answer:", ["A. Drawing", "B. Writing", "C. Eating", "D. Stirring"], index=0)
        
        st.markdown("**Q3. A bat and a ball cost Rs.110. The bat costs Rs.100 more than the ball. How much is the ball?**")
        ans3 = st.radio("Select Q3 Answer:", ["A. Rs.10", "B. Rs.5", "C. Rs.0", "D. Rs.15"], index=0)
        
        submit_btn = st.form_submit_with_button("Submit Test for Evaluation")
        
    if submit_btn:
        score = 0
        # Check answers based on the chosen option letters
        if "B. 32" in ans1: score += 1
        if "C. Eating" in ans2: score += 1
        if "B. Rs.5" in ans3: score += 1
            
        # Class 12 Logic calculation
        calculated_iq = 100 + (score * 15) - ((3 - score) * 10)
        
        st.success(f"🎉 Test Finished, {name}! Correct Answers: {score}/3")
        st.metric(label="Your Calculated IQ Score", value=f"{calculated_iq} Points")
        
        # --- A. SAVE TO MYSQL DATABASE ---
        db = get_db_connection()
        cursor = db.cursor()
        query = "INSERT INTO StudentScores VALUES (%s, %s, %s)"
        cursor.execute(query, (name, score, calculated_iq))
        db.commit()
        cursor.close()
        db.close()
        st.success("💾 Marks successfully saved to MySQL database table!")
        
        # --- B. SAVE TO TEXT FILE LOG ---
        my_file = open("iq_report_log.txt", "a")
        my_file.write("Student: " + name + " | Score: " + str(score) + "/3 | IQ: " + str(calculated_iq) + "\n")
        my_file.close()
        st.success("📝 Report sheet successfully appended to iq_report_log.txt!")
        
        # --- C. GENERATE GRAPH ON THE WEBPAGE ---
        fig, ax = plt.subplots(figsize=(6, 4))
        categories = ['Below Average', 'Your Score', 'Genius Level']
        benchmarks = [85, calculated_iq, 130]
        bar_colors = ['#ff4b4b', '#1f77b4', '#2ca02c']
        
        ax.bar(categories, benchmarks, color=bar_colors)
        ax.set_ylabel("IQ Score Points")
        ax.set_title(f"IQ Classification Placement for {name}")
        
        # Streamlit specific command to render the graph directly into the website layout!
        st.pyplot(fig)
        st.balloons()

# ==========================================
# CHOICE 2: VIEW ALL SQL RECORDS
# ==========================================
elif choice == "2. View All SQL Records":
    st.subheader("📊 Complete SQL Database Records")
    try:
        db = get_db_connection()
        cursor = db.cursor()
        cursor.execute("SELECT * FROM StudentScores")
        all_records = cursor.fetchall()
        cursor.close()
        db.close()
        
        if len(all_records) == 0:
            st.info("No student history found in the database yet.")
        else:
            for row in all_records:
                st.markdown(f"👤 **Name:** {row[0]} | 🎯 **Score:** {row[1]}/3 | 💡 **Final IQ:** {row[2]}")
    except Exception as e:
        st.error(f"Database error: {e}. Make sure your MySQL server is running locally.")

# ==========================================
# CHOICE 3: READ PAST TEXT LOGS
# ==========================================
elif choice == "3. Read Past Text Logs":
    st.subheader("📋 Data directly from Text File Log")
    try:
        my_file = open("iq_report_log.txt", "r")
        saved_lines = my_file.readlines()
        my_file.close()
        
        if len(saved_lines) == 0:
            st.warning("The text log file is currently empty.")
        else:
            for line in saved_lines:
                st.code(line.strip()) # Renders each text file line in a clean text block
    except FileNotFoundError:
        st.error("No log file exists yet. Take an IQ test first to create the text file!")
