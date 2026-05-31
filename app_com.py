import streamlit as st
import sqlite3
DB_NAME = 'tasks.db'
def init_db():
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS tasks(id INTEGER PRIMARY KEY AUTOINCREMENT,name TEXT NOT NULL,done INTEGER NOT NULL)''')
    conn.commit()
    conn.close()
def add_task(name,done=0):
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute('INSERT INTO tasks (name,done)VALUES(?,?)',(name,done))
    conn.commit()
    conn.close()
def get_tasks():
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute('SELECT id, name, done FROM tasks ORDER BY id')
    rows = c.fetchall()
    conn.close()
    return [{'id': r[0],'name': r[1],'done': bool(r[2])}for r in rows]
def toggle_task(task_id):
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute('UPDATE tasks SET done = NOT done WHERE id = ?',(task_id,))
    conn.commit()
    conn.close()
def remove_task(task_id):
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute('DELETE FROM tasks WHERE id = ?',(task_id,))
    conn.commit()
    conn.close()
init_db()
st.set_page_config(page_title="Todo List", page_icon="📓")
st.title("TODO LIST")
with st.form("Add Task"):
    new_task = st.text_input("New Task")
    submitted = st.form_submit_button("Submit")
    if submitted and new_task.strip():
        add_task(new_task)
        st.rerun()
tasks = get_tasks()
for task in tasks:
    col1, col2, col3 = st.columns([3, 1, 1])
    with col1:
        if task['done']:
            st.write(f"~~{task['name']}~~ ✅")
        else:
            st.write(f"{task['name']}")
    with col2:
        if task['done']:
            toggle_btn_name = 'To Do'
        else:
            toggle_btn_name = 'Done'
        toggle_btn = st.button(toggle_btn_name, key=f"t{task['id']}")
        if toggle_btn:
            toggle_task(task['id'])
            st.rerun()
    with col3:
        remove_btn = st.button("Remove", key=f"r{task['id']}")
        if remove_btn:
            remove_task(task['id'])
            st.rerun()