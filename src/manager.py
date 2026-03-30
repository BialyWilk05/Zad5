from src.models import Apartment, Bill, Parameters, Tenant, Transfer


class Manager:
    def __init__(self, parameters: Parameters):
        self.parameters = parameters 

        self.apartments = {}
        self.tenants = {}
        self.transfers = []
        self.bills = []
       
        self.load_data()

    def load_data(self):
        self.apartments = Apartment.from_json_file(self.parameters.apartments_json_path)
        self.tenants = Tenant.from_json_file(self.parameters.tenants_json_path)
        self.transfers = Transfer.from_json_file(self.parameters.transfers_json_path)
        self.bills = Bill.from_json_file(self.parameters.bills_json_path)

    def check_tenants_apartment_keys(self) -> bool:
        for tenant in self.tenants.values():
            if tenant.apartment not in self.apartments:
                return False
        return True
    
    def get_apartment_costs(self, apartment_key, year = None, month = None):
        if apartment_key not in self.apartments:
            return None
        total = 0.0
        for bill in self.bills:
            match_apartment = bill.apartment == apartment_key
            match_year = (year is None) or (bill.settlement_year == year)
            match_month = (month is None) or (bill.settlement_month == month)
            if match_apartment and match_year and match_month:
                total += bill.amount_pln
        return total
    
    def get_apartment_settlement(self, apartment_key: str, year: int = None, month: int = None):
        costs = self.get_apartment_costs(apartment_key, year, month)
        if costs is None:
            return None
        total_payments = 0.0
        for transfer in self.transfers:
            tenant = self.tenants.get(transfer.tenant)
            if tenant and tenant.apartment == apartment_key:
                match_year = (year is None) or (transfer.settlement_year == year)
                match_month = (month is None) or (transfer.settlement_month == month)
                
                if match_year and match_month:
                    total_payments += transfer.amount_pln

        return total_payments - costs

    def get_tenant_settlements(self, apartment_key: str, year: int, month: int):
        total_costs = self.get_apartment_costs(apartment_key, year, month)
        active_tenants = [
        t_id for t_id, t in self.tenants.items() 
        if t.apartment == apartment_key
        ]
        if not active_tenants or total_costs is None or total_costs == 0:
            return {}
        share = total_costs / len(active_tenants)
        return {t_id: round(share, 2) for t_id in active_tenants}