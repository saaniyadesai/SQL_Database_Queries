# Retrieve SubjectID and Age of subjects whose age is greater than 70.
querydb1 = ("""
SELECT SubjectID
, Age
FROM Subject
WHERE Age > 70;
""")

# Retrieve all female SubjectID who have a healthy BMI (18.5 to 24.9). Sort the results in descending order.
querydb2 = ("""
SELECT SubjectID
, BMI
FROM Subject
WHERE Sex = 'F'
AND BMI BETWEEN 18.5 AND 24.9
ORDER BY BMI DESC;
""")

# Retrieve the Visit IDs of Subject 'ZNQOVZV'. 
querydb3 = ("""
SELECT VisitID
FROM ID
WHERE SubjectID LIKE 'ZNQOVZV';
""")

# Retrieve distinct SubjectIDs who have metabolomics samples and are insulin-resistant
querydb4 = ("""
SELECT Subject.SubjectID
FROM Subject
INNER JOIN Metabolome
ON Metabolome.SubjectID = Subject.SubjectID
WHERE IRIS = 'IR';
""")

# Retrieve the unique KEGG IDs that have been annotated for the following peaks
querydb5 = (""" 
SELECT DISTINCT KEGG
FROM Annotation
WHERE PeakID IN ('nHILIC_121.0505_3.5', 'nHILIC_130.0872_6.3', 'nHILIC_133.0506_2.3', 'nHILIC_133.0506_4.4');
""")

# Retrieve the minimum, maximum and average age of Subjects
querydb6 = ("""
SELECT MIN(Age)
, MAX(Age)
, AVG(Age)
FROM Subject;
""")

# Retrieve the list of pathways from the annotation data, and the count of how many times each pathway has been annotated. 
# Display only pathways that have a count of at least 10. Order the results by the number of annotations in descending order.
querydb7 = ("""
SELECT DISTINCT COUNT(Pathway) 
, Pathway
FROM Annotation
GROUP BY Pathway
HAVING COUNT(Pathway) > 10
ORDER BY COUNT(Pathway) DESC;
""")

# Retrieve the maximum abundance of the transcript 'A1BG' for subject 'ZOZOW1T' across all samples
querydb8 = ("""
SELECT MAX(A1BG)
FROM Transcript
WHERE SampleID LIKE 'ZOZOW1T%';
""")

querydb9 = ("""
SELECT Age
, BMI 
FROM Subject
WHERE AGE IS NOT NULL
AND BMI IS NOT NULL;
""")