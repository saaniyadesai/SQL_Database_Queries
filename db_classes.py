# import sys to exit the system in filenotfound error
import sys

# import sqlite for database connection
import sqlite3

# import seaborn and matplotlib for question 9 
import matplotlib.pyplot as plt
import seaborn as sns

# import the sqlscript to create tables 
from createdb_sqlscript import createdb_sqlscript

# import queries from assessment2_querydb.py
from querydb import *


class DatabaseManager:

    # dict used to map the queries - used in the runQueries function 
    queryMap = {1:querydb1, 2:querydb2, 3:querydb3, 4:querydb4, 5:querydb5, 6:querydb6, 7:querydb7, 8:querydb8, 9:querydb9}

    # constructor
    def __init__(self, databasename):
        self.databasename = databasename
        self.con = sqlite3.connect(f'{databasename}') # connection object 'con' = the connection to the database 
        self.cur = self.con.cursor() # cursor object 'cur' = database object used to loop through rows of data
    
    # function to create database
    def createDB(self):
        self.cur.executescript(createdb_sqlscript)
    
    # function to set the value of a cell as 'NULL'
    def setNULL(self, value):
        if value == 'NA' or value == 'Unknown' or value == '':
            value = None
        return value 
    
    # function to split the metabolite identity 
    def cleanMetaboliteIdentity(self, identity):
        splitby = ['(1)', '(2)', '(3)', '(4)', '(5)']
        for value in splitby:
            if identity.endswith(value):
                identity = identity.split(value)
                identity = identity[0]
        return identity
    
    # function to load data into the subject table 
    def loadSubject (self, filepath):
        try:
            with open(filepath) as subject:
                subject.readline()
                for line in subject:
                    line = line.rstrip().split(',')

                    # assign variables to indexes in line
                    ID = self.setNULL(line[0])
                    sex = self.setNULL(line[2])
                    age = self.setNULL(line[3])
                    bmi = self.setNULL(line[4])
                    IRIS = self.setNULL(line[6])

                    # insert the columns into the table
                    self.cur.execute('INSERT INTO Subject (SubjectID, Sex, Age, BMI, IRIS) VALUES (?, ?, ?, ?, ?);', (ID, sex, age, bmi, IRIS))
                self.con.commit()
        except FileNotFoundError:
            sys.exit()

    # function to process ID files 
    def processIDs (self, file_list):
        uniqueIDs = set()
        for file in file_list:
            self.loadID(file, uniqueIDs)

    # function to load data into the ID table 
    def loadID (self, filepath, uniqueIDs):
        try:
            with open(filepath) as file:
                file.readline()
                for line in file:
                    line = line.rstrip().split('\t')
                    sampleID = line[0]

                    splitID = sampleID.split('-')
                    subjectID = splitID[0]
                    visitID = splitID[1]

                    if sampleID not in uniqueIDs:
                        self.cur.execute('INSERT INTO ID (SampleID, SubjectID, VisitID) VALUES (?, ?, ?);', (sampleID, subjectID, visitID))
                        uniqueIDs.add(sampleID)
                self.con.commit()
        except: 
            sys.exit()

    # function to load data into the Transcript table 
    def loadTranscript (self, filepath):
        try:
            with open(filepath) as transcript:
                transcript.readline()
                for line in transcript:
                    line = line.rstrip().split('\t')
                    sampleID = self.setNULL(line[0])
                    transcript = self.setNULL(line[1])

                    self.cur.execute('INSERT INTO Transcript (SampleID, A1BG) VALUES (?, ?);', (sampleID, transcript))
                self.con.commit()
        except:
            sys.exit()

    # function to load data into the Metabolome table 
    def loadMetabolome (self, filepath):
        uniqueIDs = set()
        try:
            with open(filepath) as metabolome:
                metabolome.readline()
                for line in metabolome:
                    line = line.rstrip().split('\t')
                    subjectID = line[0]
                    subjectID = subjectID.split('-')[0]
                    if subjectID not in uniqueIDs:
                        self.cur.execute('INSERT INTO Metabolome (SubjectID) VALUES (?);', (subjectID,))
                        uniqueIDs.add(subjectID)
                self.con.commit()
        except:
            sys.exit()

    # function to load data into the Annotation table 
    def loadAnnotation(self, filepath):
        try:
            with open(filepath) as annotation: 
                annotation.readline()
                for line in annotation:
                    line = line.rstrip().split(',')
                    ID = self.setNULL(line[0])

                    identity = self.cleanMetaboliteIdentity(self.setNULL(line[1]))
                    
                    if '|' in identity:
                        identity = identity.split('|')

                    KEGG = self.setNULL(line[2])
                    if KEGG and '|' in KEGG:
                        KEGG = KEGG.split('|')
                        KEGG1 = KEGG[0]
                        KEGG2 = KEGG[1]
                    else:
                        KEGG1 = False

                    pathway = self.setNULL(line[5])

                    if KEGG1:
                        self.cur.execute('INSERT INTO Annotation (PeakID, MetaboliteIdentity, KEGG, Pathway) VALUES (?, ?, ?, ?);', (ID, identity[0], KEGG1, pathway))
                        self.cur.execute('INSERT INTO Annotation (PeakID, MetaboliteIdentity, KEGG, Pathway) VALUES (?, ?, ?, ?);', (ID, identity[1], KEGG2, pathway))
                    elif type(identity) == list:
                        self.cur.execute('INSERT INTO Annotation (PeakID, MetaboliteIdentity, KEGG, Pathway) VALUES (?, ?, ?, ?);', (ID, identity[0], KEGG, pathway))
                        self.cur.execute('INSERT INTO Annotation (PeakID, MetaboliteIdentity, KEGG, Pathway) VALUES (?, ?, ?, ?);', (ID, identity[1], KEGG, pathway))
                    else:
                        self.cur.execute('INSERT INTO Annotation (PeakID, MetaboliteIdentity, KEGG, Pathway) VALUES (?, ?, ?, ?);', (ID, identity, KEGG, pathway))
                self.con.commit()
        except:
            sys.exit()
            
    # function to print rows to the console from sqlite3 queries
    def runQueries(self, query_number):
        query = self.queryMap[query_number]
        self.cur.execute(query)
        # Fetch all rows from the table
        rows = self.cur.fetchall()
        # Print the table rows
        for row in rows:
            if query_number == 6:
                print(f'{row[0]}\t{row[1]}\t{row[2]}')
            elif query_number in (3, 4, 5, 8):
                print(row[0])
            else:
                print(f'{row[0]}\t{row[1]}')
        
        # generate scatterplot for query 9 
        if query_number == 9:
            self.createScatterplot(rows)

        # close the cursor and the connection
        self.cur.close()
        self.con.close()

    # function to create a scatterplot for query 9 
    def createScatterplot(self, rows):
        x_values = []
        y_values = []
        for row in rows:
            x_values.append(row[0])
            y_values.append(row[1])

        # create scatterplot of Age vs BMI
        sns.scatterplot(x = x_values, y = y_values)
        plt.xlabel('Age')
        plt.ylabel('BMI')
        plt.title('Scatterplot of Age vs BMI')
        plt.savefig('age_bmi_scatterplot.png', format='png', dpi=300)
        plt.close()