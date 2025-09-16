def insert_patient_data(name, age):
    """
    Function to insert patient data into database.
    We want to enforce:
        - name must be a string
        - age must be an integer
    """

    # Check if name is a string
    if type(name) is not str:
        # raise TypeError()
        print("Error: 'name' must be a string")
        return  # stop execution if invalid

    # Check if age is an integer
    if type(age) is not int:
        print("Error: 'age' must be an integer")
        return

    # If all validations pass, continue with insertion
    print(f"Name: {name}")
    print(f"Age: {age}")
    print("Inserted into database successfully!")


# ✅ Correct usage
# insert_patient_data("Alice", 30)

# ❌ Wrong usage
# insert_patient_data("Bob", "thirty")   # age is not int
# insert_patient_data(1234, 40)          # name is not str


# pydantic solve this errors , it make sures , all type validations and data validation 
# define pydantic model , that represents the ideal schema of the data , 
# this includes the expected fields , their types ,and validation constrints (eg: gt>0 )
# instantiatte the model with raw input data (usually a dict or json like)
# pydantic will auto matically vaidate the data and coerce it into the corect pyton types (if possible)
# if the data doent meet the models requiremnets , pydantic raises a ValidationError
# pass the validated model obj to funs or use it throught the code base 
# this ensures that every part of ur progrma works clean , safe ,logically valid data
# 
#  
