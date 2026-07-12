#!/usr/bin/env python
# coding: utf-8

# ## Read Excel File and Load it to SQL Server

# Developed a Python pipeline to import Excel data into a Pandas DataFrame and load the processed dataset into a local SQL Server database.

# In[1]:


#Import libraries
import pandas as pd 
import numpy as np 
import mysql.connector


# ### Read and Transform data

# In[93]:


#Read excel file
data = pd.read_excel('Pasta1-dados INCA.xlsx')
data.head()


# In[95]:


#Information about the dataframe
data.info()


# In[97]:


#Fix column manes
#Column names have quotes on their names, so we are gonna take them away
new_name = []
for i in range(0, len(data.columns)):
    new_name.append(data.columns[i].replace('"',''))
#Add the new column names
data = data.set_axis(new_name, axis=1)
print(data.columns)


# In[99]:


#Print the new info
data.info()


# In[101]:


#Print the new dataframe to check everything is ok
data.head()


# In[103]:


#Convert sex type to binary
#Female = 1
#Male = 0
for i,j in enumerate(data.sexo):
    if j in '"Fem"':
        data['sexo'].values[i] = 1
    else:
        data['sexo'].values[i] = 0
#Print the 5 first rows from the dataframe
data.head()


# In[105]:


#Convert gptumor data to int
#Loco = 0
#Mtx = 1
#Hemato = 2
for i,j in enumerate(data.gptumor):
    if j in '"Loco"':
        data.gptumor.values[i] = 0
    elif j in '"Mtx"':
        data.gptumor.values[i] = 1
    else:
        data.gptumor.values[i] = 2
#Print of the dataframe
data.head()


# In[107]:


#Convert desnut data type to binary
#With desnutrition = 1
#No desnutrition = 0
for i,j in enumerate(data.desnut):
    if j in '"n"':
        data['desnut'].values[i] = 0
    else:
        data['desnut'].values[i] = 1
#Print of the dataframe
data.head()


# In[109]:


#Convert comorbi data type to binary
#With comorbidity = 1
#No comorbidity = 0
for i,j in enumerate(data.comorbi):
    if j in '"n"':
        data.comorbi.values[i] = 0
    else:
        data['comorbi'].values[i] = 1
#Print of the dataframe
data.head()


# In[111]:


#Convert leucopenia data type to binary
#With leucopenia = 1
#No leucopenia = 0
for i, j in enumerate(data['leucopenia']):
    if j in '"y"':
        data.leucopenia.values[i] = 1
    else:
        data.leucopenia.values[i] = 0
#Print of the dataframe
data.head()


# ## Connect to MySQL server

# In[114]:


#Connect to the database
connection = mysql.connector.connect(host = 'localhost',
                            user = 'root', 
                            port = 8889,
                            password = 'root',
                            database = 'FMRP')


# In[122]:


#Convert pandas dataframe to a format for MySQL table insertion 
#Import library
from sqlalchemy import create_engine

#Create a SQLAlchemy engine to connect to mysql database
engine = create_engine('mysql+mysqlconnector://root:root@localhost:8889/FMRP')

#Convert dataframe to a format for MySQL table insertion 
data.to_sql('Cancer', con=engine, if_exists='append', index=False)


# # Convert to 
