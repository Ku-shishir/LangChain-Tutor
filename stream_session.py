import streamlit as st

st.title("Session State")
# count = 0
# if st.button("Add 1"):
#     count += 1
# st.write(f"count: {count}")
# =========================================
# if "count" not in st.session_state:
#     st.session_state.count = 0
# if st.button("Add 1"):
#     st.session_state.count += 1
# st.write(f"count:{st.session_state.count}")
# =========================================
# st.session_state.name = "shishir"   # dot access
# st.session_state["age"] = 20        # bracket access
# city = st.session_state.get("city", default="Unknown")   # default value
# st.write(st.session_state.name, st.session_state["age"],city)
# st.write(st.session_state.keys())
# st.write(st.session_state.items())
# st.write(st.session_state.values())
# =========================================
# if "temp" not in st.session_state:
#     st.session_state.temp = "demo"    # sample value

# if st.button("Rempve temp"):
#     st.session_state.pop(key="temp", default=None)  # safe delete

# st.write("State now:", dict(st.session_state))
# =========================================
# if "user_name" not in st.session_state:
#     st.session_state.user_name = ""
# st.text_input("Nam",key="user_name")
# st.number_input("Age",0,100,key="user_age")
# st.write(f"User name is {st.session_state['user_name']} and age is {st.session_state['user_age']}")
# =========================================
# if "cb_count" not in st.session_state:
#     st.session_state.cb_count = 0

# def increament():
#     st.session_state.cb_count += 1

# st.button("Increament",on_click=increament)
# st.write(f"Count: {st.session_state.cb_count}")
# =========================================
# def mark_changed():
#     st.session_state.changed = True

# st.button("Click me", on_click=mark_changed)
# st.write("Changed:", st.session_state.get(key='changed', default=False))

## *******----------------> Problem *******<-------------------##

# problem-1 ______________
# if "count" not in st.session_state:
#     st.session_state.count = 0
# if st.button("Add 1"):
#     st.session_state.count += 1
# if st.button("Reduce 1"):
#     st.session_state.count -= 1
# st.write(f"Count: {st.session_state.count}")

# problem-2 _______________
# if "toggle" not in st.session_state:
#     st.session_state.toggle = False
# if st.button("Toggle"):
#     st.session_state.toggle = not st.session_state.toggle
# st.write("Toggle is", "NO" if st.session_state.toggle else "Yes")

# problem-3 _________________
# st.session_state.user_name = ""
# name = st.text_input("Enter your name")
# if st.button("save"):
#     st.session_state.user_name = name
# if st.session_state.user_name:
#     st.write(f"Well come {st.session_state.user_name}")

# problem-4 _________________
# if "tasks" not in st.session_state:
#     st.session_state.tasks = []
# task = st.text_input("New Task")

# if st.button("Add Task"):
#     st.session_state.tasks.append(task)
# for i, t in enumerate(st.session_state.tasks, 1):
#     st.write(i, t)

# problem-5 _________________
# if "messages" not in st.session_state:
#     st.session_state.messages = []
# msg = st.text_input("You: ")
# if st.button("Send"):
#     st.session_state.messages.append(msg)
# for m in st.session_state.messages:
#     st.write("🧑", m)

# problem-6 _________________
# if "messages" not in st.session_state:
#     st.session_state.messages = []
# if st.button("Add Hello"):
#     st.session_state.messages.append("Hello")
# if st.button("Clear"):
#     st.session_state.messages = []
# st.write(st.session_state.messages)

# problem-7 _________________

# st.session_state.setdefault("page","home")    # home is default page

# if st.button("Home"):
#     st.session_state.page = "home"

# if st.button("About"):
#     st.session_state.page = "about"

# if st.session_state.page == "home":
#     st.title("Home Page")

# if st.session_state.page == "about":
#     st.title("About Page")

# problem-8 _________________

# st.session_state.setdefault("level", "Beginner")

# level = st.selectbox(
#     "Choose level",
#     ["Beginner", "Intermediate", "Advanced"],
#     index=["Beginner", "Intermediate", "Advanced"].index(st.session_state.level)
# )

# st.session_state.level = level
# st.write("Selected:", st.session_state.level)

# # problem-9 _________________

# st.session_state.setdefault("submitted", False)

# if st.button("Submit", disabled=st.session_state.submitted):
#     st.session_state.submitted = True

# st.write("Submitted:", st.session_state.submitted)

# problem-10 _________________
# st.session_state.setdefault("messages", [])

# msg = st.text_input("Message")

# if st.button("Send"):
#     st.session_state.messages.append({
#         'role':'user',
#         'content':msg
#     })
#     st.session_state.messages.append(
#         {"role": "assistant", "content": "This is a reply"}
#     )

# for m in st.session_state.messages:
#     st.write(f"{m['role'].upper()}: {m['content']}")

# problem-11 _________________
# import streamlit as st

# st.session_state.setdefault("messages", [])
# N = 3

# msg = st.text_input("Message")

# if st.button("Send"):
#     st.session_state.messages.append(msg)
#     st.session_state.messages = st.session_state.messages[-N:]

# st.write(st.session_state.messages)

# problem-12 ___________________
import streamlit as st

st.session_state.setdefault("step", 1)

if st.session_state.step == 1:
    st.session_state.name = st.text_input("Name")
    if st.button("Next"):
        st.session_state.step = 2

elif st.session_state.step == 2:
    st.session_state.level = st.selectbox("Level", ["Beginner", "Advanced"])
    if st.button("Confirm"):
        st.session_state.step = 3

elif st.session_state.step == 3:
    st.write("Name:", st.session_state.name)
    st.write("Level:", st.session_state.level)


