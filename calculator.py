import streamlit as st
st.title(' Calculator app using streamlit')

st.write('---------------------------')
num1 = st.number_input(label ='Enter the first number')
num2 = st.number_input(label ='Enter the second number')
operation = st.radio('select the operation',('Add','Subtract','Multiply','Divide'))

ans = 0
def calculate():
  if operation == 'Add':
    ans = num1 + num2
  elif operation == 'Subtract':
    ans = num1 - num2
  elif operation == 'Multiply':
    ans = num1 * num2
  elif operation == 'Divide':
    ans = num1 / num2
  else:
    ans = 'Not defined'
  st.success(f'Answer = {ans}')
if st.button('Calculate Result'):
     calculate()
