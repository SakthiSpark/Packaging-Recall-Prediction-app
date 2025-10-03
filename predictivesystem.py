# -*- coding: utf-8 -*-
"""
Created on Fri Oct  3 08:16:22 2025

@author: Sakthi Spark
"""

import numpy as np
import pickle
#loading the saved model
loaded_model=pickle.load(open('C:\Users\Sakthi Spark\Desktop\AI and ML\Model deploying\Packaging Data','rb'))

X_new = X_test[80]

prediction = loaded_model.predict(X_new)
print(prediction)

if (prediction[0]==0):
  print('Product wont be recalled ')
else:
  print('Product will be recalled')