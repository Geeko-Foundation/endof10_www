# New Endof10 Django Wagtail Site

A new website for the Endof10 initiative, using Django Wagtail CMS.
For more info on Wagtail CMS: https://wagtail.io/

To install Wagtail CMS by hand type the following commands:

1. Create virtual environment and activate it
   ```
   mkdir ./endof10_www
   cd ./endof10_www
   python3 -m venv .venv
   source .venv/bin/activate
   ```
2. Install Django, Wagtail CMS and other required packages
   ```
   pip install wagtail
   ```
   
3. Get this repo
   ```
    gh repo clone Geeko-Foundation/endof10-www
   ```
   
4. Prepare database and create superuser:
   ```
    python manage.py migrate
    python manage.py createsuperuser    
   ```
   
5. Run testserver
   ```
   cd ./endof10
   ./manage.py runserver
   ```
This will show a basic website at http://localhost:8000 with the Wagtail available at http://localhost:8000/admin/

