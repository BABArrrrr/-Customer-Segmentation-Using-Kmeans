import streamlit as st
import pickle
import numpy as np








kmean = pickle.load(open('KMean Model.pkl','rb'))




def Kmean_fun(Age,AverageSpend,VisitPerWeek,PromotionInterest):

  new_customer = np.array([[Age,AverageSpend,VisitPerWeek,PromotionInterest]])
  res = kmean.predict(new_customer)

  if res[0] ==0:
    return 'Daily'
  elif res[0]==1:
    return 'Weekend'
  else:
    return 'Promotion'









st.title('Customer Clustering App')
st.write('Enter Customer Details')

col1, col2 = st.columns(2)

with col1:

    st.subheader('Customer Age')
    age= st.number_input('Age',min_value=18, max_value=100, value=40)
    
with col2:

    st.subheader('Customer Spend Time')
    avg_spend= st.number_input('Enter Spend Time',min_value=0.0, max_value=1000.0, value=30.0)

col1, col2 = st.columns(2)    
with col1:

    st.subheader('Visit Per Week')
    visit_per_week = st.number_input('Enter Visit Per Week',min_value=0, max_value=20, value=4)
with col2:

    st.subheader('Promotion Interest')
    promotion_interest = st.number_input('Enter Promotion Interest',min_value=0, max_value=10, value=7)


if st.button('Prediction'):
    cluster_label = Kmean_fun(age,avg_spend,visit_per_week,promotion_interest)
    st.success(f'The customer belongs to the {cluster_label} cluster')