> *The following script was submitted in part fullfilment of the requirements for the degree of Master of Science (Bioinformatics) at the University of Glasgow.*

## Description
A subset of data collected after multi-omics profiling of 106 healthy patients from the 2020 paper by Ahadi et al. was used in this assessment. This study aimed to characterize molecular changes that occur throughout the aging process by measuring transcriptomic, proteomic, and metabolomic samples from patients between 29 and 75 years old. They also aimed to compare aging markers between insulin-resistant and insulin-sensitive patients. This project aimed to create a Python program to implement a database load and fetch operation. This script reads data stored in files from this study, loads data relevant to the queries provided, and prints the answers to these queries to the console in a formatted manner.  

# assessmentscript.py
The program was designed over 4 files: the main assessment file containing instructions in each optional flag case, a DatabaseManager class containing the necessary functions for the script to run, a SQLite script (DDL) that is run via the executescript() function to create the database tables, and a script containing each database query (DML). The script is designed to read data from the set of provided files, the names of which are hard-coded into the script. 

Argparse was used to add the 4 arguments necessary for the script to run in the 

python <program>.py [–-createdb] [–-loaddb] [–-querydb=n] <SQLite database file>

format. While the “databasename” flag is required when running the main script, the –createdb, –loaddb, and –querydb=n flag are optional.

# Queries
1.	Retrieve SubjectID and Age of subjects whose age is greater than 70.
2.	Retrieve all female SubjectID who have a healthy BMI (18.5 to 24.9). Sort the results in descending order.
3.	Retrieve the Visit IDs of Subject 'ZNQOVZV'. This query will be easy if the Visit ID information has been correctly parsed and stored into the database.
4.	Retrieve distinct SubjectIDs who have metabolomics samples and are insulin-resistant.
5.	Retrieve the unique KEGG IDs that have been annotated for the following peaks: 
    a.	'nHILIC_121.0505_3.5'
    b.	'nHILIC_130.0872_6.3'
    c.	'nHILIC_133.0506_2.3'
    d.	'nHILIC_133.0506_4.4'
6.	Retrieve the minimum, maximum and average age of Subjects.
7.	Retrieve the list of pathways from the annotation data, and the count of how many times each pathway has been annotated. Display only pathways that have a count of at least 10. Order the results by the number of annotations in descending order.
8.	Retrieve the maximum abundance of the transcript 'A1BG' for subject 'ZOZOW1T' across all samples.
9.	Retrieve the subjects’ age and BMI. If there are NULL values in the Age or BMI columns, that subject should be omitted from the results. 

## Structure 
A database entity-relationship diagram can be found at: SQL_Database_Queries/image_ERD.png

The structure of the folder is as follows: 
```markdown
    SQL_Database_Queries/
    ├── reference_files
    │   ├── HMP_metabolome_abundance.tsv
    │   ├── HMP_metabolome_annotation.csv
    │   ├── HMP_proteome_abundance.tsv
    │   ├── HMP_transcriptome_abundance.tsv
    │   └── Subject.tsv
    ├── assessmentscript.py
    ├── createdb_sqlscript.py
    ├── db_classes.py
    ├── image_ERD.png
    ├── querydb.py
    └── README.md
```

## References 
Ahadi, S. et al. (2020) ‘Personal aging markers and ageotypes revealed by deep longitudinal profiling’, Nature Medicine, 26(1), pp. 83–90. doi:10.1038/s41591-019-0719-5. 
