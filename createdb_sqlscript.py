# create the database schema using executescript()
createdb_sqlscript = ("""
            
CREATE TABLE IF NOT EXISTS Subject (
    SubjectID CHAR (7) UNIQUE
    , Sex CHAR (1)
    , Age NUMERIC
    , BMI NUMERIC 
    , IRIS VARCHAR (4)
    , PRIMARY KEY (SubjectID)
    );

CREATE TABLE IF NOT EXISTS ID (
    SampleID VARCHAR (15) UNIQUE
    , SubjectID CHAR (7)
    , VisitID NUMERIC
    , PRIMARY KEY (SampleID)
    , FOREIGN KEY (SubjectID) REFERENCES Subject(SubjectID)
    );

CREATE TABLE IF NOT EXISTS Transcript (
    SampleID VARCHAR (12) UNIQUE
    , A1BG NUMERIC 
    , PRIMARY KEY (SampleID)
    , FOREIGN KEY (SampleID) REFERENCES ID(SampleID)
    );

CREATE TABLE IF NOT EXISTS Metabolome (
    SubjectID CHAR (7) UNIQUE
    , PRIMARY KEY (SubjectID)
    , FOREIGN KEY (SubjectID) REFERENCES Subject(SubjectID)
    );

CREATE TABLE IF NOT EXISTS Annotation ( 
    RowID INTEGER PRIMARY KEY AUTOINCREMENT      
    , PeakID VARCHAR (25)
    , MetaboliteIdentity VARCHAR (255)
    , KEGG VARCHAR (6)
    , Pathway VARCHAR (255)
    );
            
""")