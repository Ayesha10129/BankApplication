# BankApplication
Build Backend System that supports core banking applications.

Project Overview
The Banking System is a web-based application developed using Django and Django REST Framework (DRF).

Tech Stack
    Backend: Django, Django REST Framework
    Database: SQLite
    Version Control:  GitHub
    Environment: Python Virtual Environment (venv)

Customer Registration 
     Customers can register with personal and KYC details (Aadhar, PAN, etc.).
     first_name = CharField(max_length=50)
    last_name = CharField(max_length=50)
    date_of_birth = DateField()
    email = EmailField(unique=True)
    phone = CharField(max_length=15, unique=True)
    address = TextField()
    city = CharField(max_length=50)
    state = CharField(max_length=50)
    pincode = CharField(max_length=10)
    aadhar_number = CharField(max_length=12, unique=True)
    pan_number = CharField(max_length=10, unique=True)
    kyc_document = FileField(upload_to='kyc_documents/', blank=True, null=True)
    created_at = DateTimeField(auto_now_add=True)
    updated_at = DateTimeField(auto_now=True)


        Each customer is uniquely identified by their email, phone, aadhar_number, and pan_number.
        The kyc_document field allows uploading of proof documents such as Aadhaar, PAN, or passport.The model supports automatic timestamps for creation and updates (created_at, updated_at).

        ![alt text](image-3.png)

        Client sends GET request to /api/customers/ or /api/customers/<id>/.
        URL router matches the request to CustomerViewSet.
        ViewSet calls list() (for all customers) or retrieve() (for single customer).
        Queryset fetches data from the Customer table in the database.
        Serializer converts model instances into JSON format.
        DRF Response returns the JSON data to the client.



  

Account Creation
    can open different types of accounts (Savings, Current, etc.).
    Each account is linked to a unique customer ID.
    Account balance, account number, and creation date are managed.
    
    Key Operations:
        Create Account
        View Account Details
           
        customer = ForeignKey(Customer, on_delete=models.CASCADE)
        account_number = CharField(max_length=20, unique=True)
        account_type = CharField(max_length=20, choices=(('Saving','Saving'),('Current','Current')))
        balance = DecimalField(max_digits=12, decimal_places=2, default=0.00)
        created_at = DateTimeField(auto_now_add=True)

        each account is linked to a specific customer via a foreign key.
        account_number is unique, ensuring no two accounts share the same number.
        balance is stored as a DecimalField for accurate money calculations.
        account_type can only be "Saving" or "Current".
        created_at tracks when the account was added to the system.

        ![alt text](image-1.png)

         About image: This screenshot shows the process of creating an account by selecting the account type and entering the customer’s Aadhaar number. Once submitted, a unique account number is generated and the account is linked to the customer.

Money Transfer
        Customers can transfer funds between accounts.
        Validation ensures sufficient balance and correct account numbers.
        Key Operations:
            Transfer Money
            View Transaction History

            account = ForeignKey(Account, on_delete=models.CASCADE, related_name='transactions')
            destination_account = ForeignKey(Account, on_delete=models.CASCADE, null=True, blank=True, related_name='incoming_transactions')
            amount = DecimalField(max_digits=12, decimal_places=2)
            timestamp = DateTimeField(auto_now_add=True)
            remarks = CharField(max_length=255, blank=True, null=True)
            status = CharField(max_length=20, default='SUCCESS')
       
            ![alt text](image-2.png)
            About image: This screenshot shows that when JSON data for account details and fund transfer is sent, the balances update correctly in both source and destination accounts, and the transaction is recorded successfully.

