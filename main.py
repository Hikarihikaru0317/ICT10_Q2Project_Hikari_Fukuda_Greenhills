from pyscript import document
from pyscript import display

def calculateGWA(e):
    first_name = document.getElementById('first_name').value
    last_name = document.getElementById('last_name').value
    science = document.getElementById('science_grade').value
    english = document.getElementById('english_grade').value
    ict = document.getElementById('ict_grade').value
    math = document.getElementById('math_grade').value
    filipino = document.getElementById('filipino_grade').value
    pe = document.getElementById('pe_grade').value

    outputDiv = document.getElementById("output")

    your_general_weighted_average_is = (int(science) + int(english) + int(ict) + int(math) + int(filipino) + int(pe))/6

    outputDiv.innerHTML = "<div>" + "<p> Name: " + str(first_name) + str(last_name) + " </p><br>"  + "<p> Science: " + str(science) + "</p><br>" + "<p> Math: " + math + "</p><br>" + "<p> English: " + english + "</p><br>"  + "<p> Filipino: " + filipino + "</p><br>" + "<p> ICT: " + ict + "</p><br>"  + "<p> PE: " + pe + "</p><br>" + "<p> Your general weighted average is: " + str(your_general_weighted_average_is ) + "</p><br>"  + "</div>"
    return