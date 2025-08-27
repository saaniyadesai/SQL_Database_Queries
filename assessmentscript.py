# https://docs.python.org was used as a reference for sqlite3 (executescript(), fetchall())
# stackoverflow was used for help with autoincrementing 
# chatGPT was used to debug setting Null values when KEGG = '' and for help using argparse

# import argparse to make the command line
import argparse

# set paths 
from pathlib import Path

# import DatabaseManager 
from db_classes import DatabaseManager

# ----------------------------------- #

# instantiate ArgumentParser object
parser = argparse.ArgumentParser(
    description='Programming and Databases Assessment',
    formatter_class= argparse.ArgumentDefaultsHelpFormatter)

# adding arguments 
parser.add_argument('--createdb', action='store_true')
parser.add_argument('--loaddb', action='store_true')
parser.add_argument('--querydb', type = int)
parser.add_argument('databasename')

args = parser.parse_args()
createdb = args.createdb
loaddb = args.loaddb
querydb = args.querydb
databasename = args.databasename

# ----------------------------------- #

base_dir = Path.home() / 'SQL_Database_Queries'
csv_path = base_dir / 'reference_files'

# ----------------------------------- #

# set filepaths
subjectpath = csv_path / 'Subject.csv'
metabolomeannotation = csv_path / 'HMP_metabolome_annotation.csv'
metabolomeabundance = csv_path / 'HMP_metabolome_abundance.tsv'
proteomeabundance = csv_path / 'HMP_proteome_abundance.tsv'
transcriptomeabundance = csv_path / 'HMP_transcriptome_abundance.tsv'

# ----------------------------------- #

# create a new database and open a database connection
db_manager = DatabaseManager(databasename)

# ----------------------------------- #

if args.createdb:
    # create database schema by executing script 
    db_manager.createDB()

# ----------------------------------- #

if args.loaddb:
    # load Subject table 
    db_manager.loadSubject(subjectpath)

    # load the ID table 
    file_list = [metabolomeabundance, proteomeabundance, transcriptomeabundance]
    db_manager.processIDs(file_list)

    # load the Transcript table 
    db_manager.loadTranscript(transcriptomeabundance)

    # load the Metabolome table 
    db_manager.loadMetabolome(metabolomeabundance)

    # load the Annotation table 
    db_manager.loadAnnotation(metabolomeannotation)

# ----------------------------------- #

if args.querydb:
    db_manager.runQueries(args.querydb)