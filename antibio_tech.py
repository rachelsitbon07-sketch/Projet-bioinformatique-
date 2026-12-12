# -*- coding: utf-8 -*-
"""
Created on Fri Nov 27 10:49:52 2026

@author: Rachou
"""

import matplotlib.pyplot as plt 
import math 
from random import randint

#definition of input and output folder and  constants 

INPUT_NAME = "data_real.csv"
INPUT_FOLDER = "input\\"
INPUT_PATH = INPUT_FOLDER + INPUT_NAME
IMAGE_FOLDER = "images\\"
OUTPUT_FOLDER = "output\\"
COL_SAMPLE_SITE = 8 
COL_TREATMENT = 2
COL_EXPERIMENTAL_DAY = 5
COL_COUNT_LIVE_BACTERIA = 9

#Fonction for read the filepath of folder 

def read_file (filepath) : 
    # open strem 
    
    print(filepath)
    # open the folder 
    f = open (filepath, 'r')
# Initialization of the list where the lines from the file will be put
    data = []
    
    # read first line + display 
    line = f.readline()
    line = line.replace('\n', '')
    
    while line != '' : 
        #process
        line_data = line.split(';')
        #get next line 
        line = f.readline()
        line = line.replace('\n', '')
#Add the data obtained to the list
        data.append(line_data)

    #close 
    f.close()
    

    return data

#Function to sort based on website examples
def filter_by_site (p_input_data, p_site_name):
    data_site = []
    data_site.append(p_input_data[0])
    #Loop over each line of the data list
    for line in p_input_data : 
#Looking for a match between the site's column value and the one we want
        if line[COL_SAMPLE_SITE] == p_site_name : 
            #We add the line with the corresponding site to the data_site list
            data_site.append(line)
    #Creating a variable to save the created output file
    output_filepath = OUTPUT_FOLDER + p_site_name + ".csv"
    #Call of the function to write the file 
    write_file(output_filepath, data_site)
    
    return data_site 

#Function to write the output file

def write_file (filepath, p_data):
    f = open (filepath, 'w')
    #Separator of each data in the line with a ;
    separator = ";"
    #Loop over each line of the data list
    for line in p_data : 
       #We attach the separator to the line of the data list
        line_data = separator.join(line)
        #We write the file from the data lines, going to a new line each time 
        f.write(line_data + "\n")
    f.close()
    
#Function to filter based on the treatment

def filter_by_treatment (p_input_data, p_treatment):
    #Initialization of the liste data_treatment 
    data_treatment = []
    data_treatment.append(p_input_data[0])
    for line in p_input_data : 
   #Correspondence between line processing and the one we want to list 
        if line[COL_TREATMENT] == p_treatment :
           #We add the line to the list
            data_treatment.append(line)
                
    return data_treatment 

#Function to create the chart from the column data

def create_graph_colon (p_input_data):
    #Call of the function filter_by_treatment twice
    data_antibiotic = filter_by_treatment(p_input_data, "Antibiotic")
    data_placebo = filter_by_treatment(p_input_data, "Placebo")
    #Initialization of the experimental days data list
    data_experimental_day = []
    #Loop for each row starting from the first one to the end of the list data
    for i in range (1, len(p_input_data)) :
        line = p_input_data[i]
        column_value = line[COL_EXPERIMENTAL_DAY]
        #Conversion of the string to an integer
        column_value_int = int(column_value)
        data_experimental_day.append(column_value_int)
   #Creating a list-type variable with unique values
    x_values = list(set(data_experimental_day))
    x_values.sort()
    
    #Initialization of lists to make the different ordinates
    #The three lists of ordinates for the antibiotic curve  
    y_values_anti_max = []
    y_values_anti_min = []
    y_values_anti_avg = []
    #The three ordered lists for the placebo curve
    y_values_placebo_max = []
    y_values_placebo_min = []
    y_values_placebo_avg = []
    
    #Loop for each x in the list of x-coordinates 
    for x_i in x_values :  
        data_count_live_bacteria = []
        #Loop for each row from 1 up to the length of the list 
        for i in range (1, len(data_antibiotic)) :
            line = data_antibiotic[i]
            #Correspondence between the value of the row's column and the value of x
            if int(line[COL_EXPERIMENTAL_DAY]) == x_i : 
                column_value = line[COL_COUNT_LIVE_BACTERIA]
                #Converting a string into a float
                column_value_float = float(column_value)
                data_count_live_bacteria.append(column_value_float)
        
       #Calculating the maximum, minimum, and average values for the antibiotic curves
        y_max = max(data_count_live_bacteria)
        y_min = min(data_count_live_bacteria)
        y_avg = sum(data_count_live_bacteria)/len(data_count_live_bacteria)
        y_values_anti_max.append(y_max)
        y_values_anti_min.append(y_min)
        y_values_anti_avg.append(y_avg)
        
       #The same thing but for the placebo curve
        data_count_live_bacteria = []
        for i in range (1, len(data_placebo)) : 
            line = data_placebo[i]
            if int(line[COL_EXPERIMENTAL_DAY]) == x_i :
                column_value = line[COL_COUNT_LIVE_BACTERIA]
                column_value_float = float(column_value)
                data_count_live_bacteria.append(column_value_float)
        
        y_max = max(data_count_live_bacteria)
        y_min = min(data_count_live_bacteria)
        y_avg = sum(data_count_live_bacteria)/len(data_count_live_bacteria)
        y_values_placebo_max.append(y_max)
        y_values_placebo_min.append(y_min)
        y_values_placebo_avg.append(y_avg)
        
        
    #Creation of graphique 
    figure, graph = plt.subplots()
    
    
    #Conversion of values to base-10 logarithm
    y_values_placebo_min = [math.log10(i) for i in y_values_placebo_min]
    y_values_placebo_avg = [math.log10(i) for i in y_values_placebo_avg]
    y_values_placebo_max = [math.log10(i) for i in y_values_placebo_max]
    y_values_anti_min = [math.log10(i) for i in y_values_anti_min]
    y_values_anti_avg = [math.log10(i) for i in y_values_anti_avg]
    y_values_anti_max = [math.log10(i) for i in y_values_anti_max]
    
    
    #On ajoute le 'label' ici pour qu'il apparaisse en premier dans la légende
    #The antibiotic curve is in red
    graph.plot(x_values, y_values_anti_min, color='red', alpha=0.25, linewidth=0.8, label='Antibiotic')
    graph.plot(x_values, y_values_anti_max, color='red', alpha=0.25, linewidth=0.8)
    #The average curve in dotted lines 
    graph.plot(x_values, y_values_anti_avg, color='grey', linestyle='--', linewidth=0.7, alpha=0.7)
    #The fill is the same color as the curves but more transparent
    graph.fill_between(x_values, y_values_anti_min, y_values_anti_max, color='red', alpha=0.15)
    
    
    #We add the 'label' here so that it appears second in the legend
    #The placebo curve is in blue   
    graph.plot(x_values, y_values_placebo_min, color='blue', alpha=0.25, linewidth=0.8, label='Placebo')
    graph.plot(x_values, y_values_placebo_max, color='blue', alpha=0.25, linewidth=0.8)
    #The average curve is in dashed lines
    graph.plot(x_values, y_values_placebo_avg, color='grey', linestyle='--', linewidth=0.7, alpha=0.7)
    #The filling is more transparent than the curves
    graph.fill_between(x_values, y_values_placebo_min, y_values_placebo_max, color='blue', alpha=0.15)
    
    #Title of graphique
    graph.set_title("Fecal live bacteria", fontsize=18, pad=10)
    #Title of abscisse 
    graph.set_xlabel("Washout day", fontsize=14, labelpad=8)
    #Title of the ordinates 
    graph.set_ylabel("log10(live bacteria/wet g)", fontsize=14, labelpad=8)
    graph.tick_params(axis='both', labelsize=11)
    
    #Adding the grid and the legend
    graph.grid(True, linestyle='--', color='grey', linewidth=1)
    graph.legend(loc='center right', fontsize=12, frameon=True)
    
   # Clean display
    plt.tight_layout()
    plt.show()
    #Saving the figure in the Images folder 
    figure.savefig (IMAGE_FOLDER + "fecal_real.png", dpi = 200)

#Function to create box plots

def create_graph_box_by_site (p_input_data, p_site_name):
    y_values_placebo = []
    #Call to the filter_by_treatment function for the placebo
    data_placebo = filter_by_treatment(p_input_data, "Placebo")
   #Loop for each row in the data_placebo list we take the value from the count_live_baccteria column
    for i in range (1, len(data_placebo)) : 
        line = data_placebo[i]
        column_value = line[COL_COUNT_LIVE_BACTERIA]
       #Conversion of a character string to a real number
        column_value_float = float(column_value)
        y_values_placebo.append(column_value_float)
    
    y_values_antibiotic = []
    #Call of the function filter_by_treatment for the antibiotic
    data_antibiotic = filter_by_treatment(p_input_data, "Antibiotic")
    for i in range (1, len(data_antibiotic)) : 
        line = data_antibiotic [i]
        print(line)
        column_value = line[COL_COUNT_LIVE_BACTERIA]
        column_value_float = float(column_value)
        y_values_antibiotic.append(column_value_float)
    
    #Initialization of the two lists for the x-coordinates of the boxes 
    x_values_placebo = []
    x_values_antibiotic = []
    #Loop for each value in the y_values_placebo list we randomly associate a value of x
    for i in y_values_placebo :
        #Randomly so that the points don't overlap 
        x_values_placebo.append( randint(90,110) / 100 ) 
        #Loop for each value in the y_values_antibiotic list, we randomly assign an x value    
    for i in y_values_antibiotic : 
        x_values_antibiotic.append( randint (190,210) / 100 ) 
        
    
    figure, graph = plt.subplots ()
    #Converting values using the base-10 logarithm
    y_values_placebo = [math.log10(i) for i in y_values_placebo]
    y_values_antibiotic = [math.log10(i) for i in y_values_antibiotic]
    #Formation of boxes 
    graph.boxplot ([y_values_placebo, y_values_antibiotic])
    graph.plot (x_values_placebo, y_values_placebo, linestyle= 'None', marker ='o')
    graph.plot (x_values_antibiotic , y_values_antibiotic , linestyle= 'None', marker ='o')
    
    bp = graph.boxplot(
        [y_values_placebo, y_values_antibiotic],
        #Fill the inside of the boxes 
        patch_artist=True,
        #Hide the black circle of the outlier
        showfliers=False
    )
    
    # Box colors: Placebo (blue) then Antibiotic (red)
    colors = ['blue', 'red']
    for box, color in zip(bp['boxes'], colors):
        box.set_facecolor(color)
        box.set_edgecolor(color)
        box.set_alpha(0.25)
        box.set_linewidth(1)
    
   # Gray color for the ends and the midpoints
    for element in ['whiskers', 'caps', 'medians']:
        for line in bp[element]:
            line.set_color('grey')
            line.set_linewidth(1)

        # We draw ABX first 
    graph.plot(x_values_antibiotic, y_values_antibiotic,linestyle='None', marker='o', markersize=7,
        color='red', alpha=0.25, label='ABX')
    #We draw placebo second
    graph.plot(x_values_placebo, y_values_placebo, linestyle='None', marker='o', markersize=7,
        color='blue', alpha=0.25, label='Placebo')
    
    #Adding the chart title and axis titles
    graph.set_title(p_site_name + " live bacteria", fontsize=18, pad=10)
    graph.set_xlabel("Treatment", fontsize=14, labelpad=8)
    graph.set_ylabel("log10(live bacteria/wet g)", fontsize=14, labelpad=8)
    
   # Hide the "1" and "2" labels while keeping the dashes on the X-axis
    graph.set_xticklabels([])
    graph.tick_params(axis='y', labelsize=11)
    
   # Grid and legend
    graph.grid(True, linestyle='--', color='grey', linewidth=1)
    graph.legend(loc='center right', fontsize=12, frameon=True)
    
    plt.tight_layout()
    plt.show()
   #Save the figure in the Images folder
    figure.savefig (IMAGE_FOLDER + p_site_name + "_real.png", dpi = 200)
    

#================================================================



# Main code 

input_data = read_file(INPUT_PATH)


#Call of the function filter_by_site that we store in variables 
data_colon = filter_by_site(input_data, "Colon")
data_caecum = filter_by_site(input_data, "Caecum")
data_ileum = filter_by_site(input_data, "Ileum")

#Calling functions to create the graph 
create_graph_colon(data_colon)
create_graph_box_by_site(data_caecum, "Caecum")
create_graph_box_by_site(data_ileum, "Ileum")


