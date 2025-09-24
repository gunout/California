# california_real_estate.py
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime, timedelta
import warnings
warnings.filterwarnings('ignore')

class CaliforniaRealEstateAnalyzer:
    def __init__(self, region_name):
        self.region = region_name
        self.colors = ['#FF6B6B', '#4ECDC4', '#45B7D1', '#F9A602', '#6A0572', 
                      '#AB83A1', '#8B0000', '#228B22', '#FFD700', '#0038A8']
        
        self.start_year = 2002
        self.end_year = 2025
        
        # Configuration spécifique à chaque région de Californie
        self.config = self._get_region_config()
        
    def _get_region_config(self):
        """Retourne la configuration spécifique pour chaque région de Californie"""
        configs = {
            "Bay Area": {
                "population_base": 7800000,
                "budget_base": 12500,
                "type": "tech_innovation",
                "specialites": ["technologie", "innovation", "finance", "education", "startups"],
                "prix_m2_base": 12000,
                "segment_immobilier": "premium_tech",
                "currency": "USD",
                "major_cities": ["San Francisco", "San Jose", "Oakland"]
            },
            "Los Angeles": {
                "population_base": 13100000,
                "budget_base": 9800,
                "type": "entertainment_commercial",
                "specialites": ["divertissement", "commerce", "tourisme", "culture", "logistique"],
                "prix_m2_base": 8500,
                "segment_immobilier": "mixed_urban",
                "currency": "USD",
                "major_cities": ["Los Angeles", "Long Beach", "Anaheim"]
            },
            "San Diego": {
                "population_base": 3300000,
                "budget_base": 5200,
                "type": "coastal_biotech",
                "specialites": ["biotechnologie", "defense", "tourisme", "education", "sante"],
                "prix_m2_base": 6500,
                "segment_immobilier": "coastal_premium",
                "currency": "USD",
                "major_cities": ["San Diego", "Carlsbad", "Escondido"]
            },
            "Sacramento": {
                "population_base": 2400000,
                "budget_base": 3200,
                "type": "government_agricultural",
                "specialites": ["gouvernement", "agriculture", "education", "sante", "logistique"],
                "prix_m2_base": 4500,
                "segment_immobilier": "affordable_capital",
                "currency": "USD",
                "major_cities": ["Sacramento", "Roseville", "Elk Grove"]
            },
            "Central Valley": {
                "population_base": 4200000,
                "budget_base": 2800,
                "type": "agricultural_industrial",
                "specialites": ["agriculture", "production", "logistique", "energie", "eau"],
                "prix_m2_base": 2800,
                "segment_immobilier": "rural_affordable",
                "currency": "USD",
                "major_cities": ["Fresno", "Bakersfield", "Stockton"]
            },
            "Inland Empire": {
                "population_base": 4600000,
                "budget_base": 3800,
                "type": "logistical_residential",
                "specialites": ["logistique", "distribution", "residentiel", "commerce", "transport"],
                "prix_m2_base": 3800,
                "segment_immobilier": "affordable_growth",
                "currency": "USD",
                "major_cities": ["Riverside", "San Bernardino", "Ontario"]
            },
            # Configuration par défaut
            "default": {
                "population_base": 2000000,
                "budget_base": 3000,
                "type": "mixed_development",
                "specialites": ["residentiel", "commerce_local", "services"],
                "prix_m2_base": 5000,
                "segment_immobilier": "mixed",
                "currency": "USD",
                "major_cities": ["Multiple cities"]
            }
        }
        
        return configs.get(self.region, configs["default"])
    
    def generate_financial_data(self):
        """Génère des données financières et immobilières pour la région de Californie"""
        print(f"🌉 Génération des données financières et immobilières pour {self.region}, Californie...")
        
        # Créer une base de données annuelle
        dates = pd.date_range(start=f'{self.start_year}-01-01', 
                             end=f'{self.end_year}-12-31', freq='Y')
        
        data = {'Year': [date.year for date in dates]}
        
        # Données démographiques
        data['Population'] = self._simulate_population(dates)
        data['Households'] = self._simulate_households(dates)
        data['Median_Income'] = self._simulate_median_income(dates)
        
        # Recettes régionales (en millions de dollars)
        data['Total_Revenue'] = self._simulate_total_revenue(dates)
        data['Property_Tax_Revenue'] = self._simulate_property_tax_revenue(dates)
        data['State_Federal_Funding'] = self._simulate_government_funding(dates)
        data['Business_Tax_Revenue'] = self._simulate_business_tax_revenue(dates)
        data['Other_Revenue'] = self._simulate_other_revenue(dates)
        
        # Dépenses régionales
        data['Total_Expenses'] = self._simulate_total_expenses(dates)
        data['Infrastructure_Expenses'] = self._simulate_infrastructure_expenses(dates)
        data['Public_Services_Expenses'] = self._simulate_public_services_expenses(dates)
        data['Education_Expenses'] = self._simulate_education_expenses(dates)
        data['Healthcare_Expenses'] = self._simulate_healthcare_expenses(dates)
        
        # Indicateurs financiers
        data['Budget_Surplus_Deficit'] = self._simulate_budget_balance(dates)
        data['Regional_Debt'] = self._simulate_regional_debt(dates)
        data['Debt_to_Revenue_Ratio'] = self._simulate_debt_ratio(dates)
        
        # Données immobilières (spécifiques à la Californie)
        data['Median_Home_Price'] = self._simulate_median_home_price(dates)
        data['Price_per_Sqft'] = self._simulate_price_per_sqft(dates)
        data['Home_Sales_Volume'] = self._simulate_home_sales(dates)
        data['New_Construction_Permits'] = self._simulate_construction_permits(dates)
        data['Rental_Vacancy_Rate'] = self._simulate_vacancy_rate(dates)
        data['Average_Rent'] = self._simulate_average_rent(dates)
        
        # Investissements spécifiques adaptés à la Californie
        data['Tech_Investment'] = self._simulate_tech_investment(dates)
        data['Infrastructure_Investment'] = self._simulate_infrastructure_investment(dates)
        data['Housing_Development_Investment'] = self._simulate_housing_investment(dates)
        data['Green_Energy_Investment'] = self._simulate_green_energy_investment(dates)
        data['Tourism_Investment'] = self._simulate_tourism_investment(dates)
        data['Agricultural_Investment'] = self._simulate_agricultural_investment(dates)
        
        df = pd.DataFrame(data)
        
        # Ajouter des tendances spécifiques au marché californien
        self._add_california_trends(df)
        
        return df
    
    def _simulate_population(self, dates):
        """Simule la population de la région"""
        base_population = self.config["population_base"]
        
        population = []
        for i, date in enumerate(dates):
            # Croissance démographique californienne
            if self.config["type"] == "tech_innovation":
                growth_rate = 0.015  # Forte croissance dans la Bay Area
            elif self.config["type"] == "entertainment_commercial":
                growth_rate = 0.012  # Croissance forte à Los Angeles
            elif self.config["type"] == "coastal_biotech":
                growth_rate = 0.010  # Croissance modérée à San Diego
            else:
                growth_rate = 0.008  # Croissance modérée ailleurs
                
            growth = 1 + growth_rate * i
            population.append(base_population * growth)
        
        return population
    
    def _simulate_households(self, dates):
        """Simule le nombre de ménages"""
        base_households = self.config["population_base"] / 2.5  # Taille moyenne des ménages en Californie
        
        households = []
        for i, date in enumerate(dates):
            growth = 1 + 0.009 * i
            households.append(base_households * growth)
        
        return households
    
    def _simulate_median_income(self, dates):
        """Simule le revenu médian"""
        # Revenu médian de base selon la région
        if self.config["type"] == "tech_innovation":
            base_income = 110000
        elif self.config["type"] == "entertainment_commercial":
            base_income = 75000
        elif self.config["type"] == "coastal_biotech":
            base_income = 85000
        else:
            base_income = 60000
        
        incomes = []
        for i, date in enumerate(dates):
            year = date.year
            # Croissance du revenu avec des variations
            if 2002 <= year <= 2007:
                growth = 1 + 0.04 * (year - 2002)
            elif 2008 <= year <= 2010:
                growth = 1 - 0.03 * (year - 2008)  # Baisse pendant la crise
            elif 2011 <= year <= 2019:
                growth = 1 + 0.035 * (year - 2011)
            elif 2020 <= year <= 2021:
                growth = 1 - 0.02  # Impact COVID
            else:
                growth = 1 + 0.04 * (year - 2022)
            
            noise = np.random.normal(1, 0.05)
            incomes.append(base_income * growth * noise)
        
        return incomes
    
    def _simulate_total_revenue(self, dates):
        """Simule les recettes totales de la région"""
        base_revenue = self.config["budget_base"]
        
        revenue = []
        for i, date in enumerate(dates):
            # Croissance économique californienne
            if self.config["type"] == "tech_innovation":
                growth_rate = 0.055  # Croissance très forte dans la tech
            elif self.config["type"] == "entertainment_commercial":
                growth_rate = 0.045  # Croissance forte à LA
            else:
                growth_rate = 0.040  # Croissance moyenne
                
            growth = 1 + growth_rate * i
            noise = np.random.normal(1, 0.08)
            revenue.append(base_revenue * growth * noise)
        
        return revenue
    
    def _simulate_property_tax_revenue(self, dates):
        """Simule les recettes de taxe foncière (Proposition 13 impact)"""
        base_tax = self.config["budget_base"] * 0.35  # Important en Californie
        
        tax_revenue = []
        for i, date in enumerate(dates):
            # Croissance limitée par la Proposition 13
            growth = 1 + 0.02 * i  # Croissance limitée
            noise = np.random.normal(1, 0.06)
            tax_revenue.append(base_tax * growth * noise)
        
        return tax_revenue
    
    def _simulate_government_funding(self, dates):
        """Simule le financement étatique et fédéral"""
        base_funding = self.config["budget_base"] * 0.25
        
        funding = []
        for i, date in enumerate(dates):
            year = date.year
            # Variations selon les budgets étatiques
            if year >= 2010:
                increase = 1 + 0.015 * (year - 2010)
            else:
                increase = 1
            
            noise = np.random.normal(1, 0.07)
            funding.append(base_funding * increase * noise)
        
        return funding
    
    def _simulate_business_tax_revenue(self, dates):
        """Simule les recettes fiscales des entreprises"""
        base_business_tax = self.config["budget_base"] * 0.20
        
        business_tax = []
        for i, date in enumerate(dates):
            # Forte croissance dans les régions tech
            multiplier = 1.8 if "technologie" in self.config["specialites"] else 1.0
            
            growth = 1 + 0.045 * i
            noise = np.random.normal(1, 0.12)
            business_tax.append(base_business_tax * growth * multiplier * noise)
        
        return business_tax
    
    def _simulate_other_revenue(self, dates):
        """Simule les autres recettes"""
        base_other = self.config["budget_base"] * 0.20
        
        other_revenue = []
        for i, date in enumerate(dates):
            growth = 1 + 0.035 * i
            noise = np.random.normal(1, 0.09)
            other_revenue.append(base_other * growth * noise)
        
        return other_revenue
    
    def _simulate_total_expenses(self, dates):
        """Simule les dépenses totales"""
        base_expenses = self.config["budget_base"] * 0.92
        
        expenses = []
        for i, date in enumerate(dates):
            growth = 1 + 0.042 * i
            noise = np.random.normal(1, 0.07)
            expenses.append(base_expenses * growth * noise)
        
        return expenses
    
    def _simulate_infrastructure_expenses(self, dates):
        """Simule les dépenses d'infrastructure"""
        base_infra = self.config["budget_base"] * 0.25
        
        infra_expenses = []
        for i, date in enumerate(dates):
            year = date.year
            # Pics d'investissement certaines années
            if year in [2005, 2012, 2018, 2023]:
                multiplier = 1.6
            else:
                multiplier = 1.0
            
            growth = 1 + 0.038 * i
            noise = np.random.normal(1, 0.15)
            infra_expenses.append(base_infra * growth * multiplier * noise)
        
        return infra_expenses
    
    def _simulate_public_services_expenses(self, dates):
        """Simule les dépenses de services publics"""
        base_services = self.config["budget_base"] * 0.30
        
        services = []
        for i, date in enumerate(dates):
            growth = 1 + 0.036 * i
            noise = np.random.normal(1, 0.05)
            services.append(base_services * growth * noise)
        
        return services
    
    def _simulate_education_expenses(self, dates):
        """Simule les dépenses éducatives"""
        base_education = self.config["budget_base"] * 0.20
        
        education = []
        for i, date in enumerate(dates):
            growth = 1 + 0.040 * i
            noise = np.random.normal(1, 0.06)
            education.append(base_education * growth * noise)
        
        return education
    
    def _simulate_healthcare_expenses(self, dates):
        """Simule les dépenses de santé"""
        base_healthcare = self.config["budget_base"] * 0.17
        
        healthcare = []
        for i, date in enumerate(dates):
            growth = 1 + 0.045 * i
            noise = np.random.normal(1, 0.07)
            healthcare.append(base_healthcare * growth * noise)
        
        return healthcare
    
    def _simulate_budget_balance(self, dates):
        """Simule le surplus/déficit budgétaire"""
        balance = []
        for i, date in enumerate(dates):
            base_balance = self.config["budget_base"] * 0.08
            
            year = date.year
            # Amélioration progressive de l'équilibre budgétaire
            if year >= 2015:
                improvement = 1 + 0.02 * (year - 2015)
            else:
                improvement = 1
            
            noise = np.random.normal(1, 0.20)
            balance.append(base_balance * improvement * noise)
        
        return balance
    
    def _simulate_regional_debt(self, dates):
        """Simule la dette régionale"""
        base_debt = self.config["budget_base"] * 0.70
        
        debt = []
        for i, date in enumerate(dates):
            year = date.year
            # Réduction progressive de la dette
            if year >= 2010:
                reduction = 1 - 0.015 * (year - 2010)
            else:
                reduction = 1.0
            
            noise = np.random.normal(1, 0.10)
            debt.append(base_debt * reduction * noise)
        
        return debt
    
    def _simulate_debt_ratio(self, dates):
        """Simule le ratio d'endettement"""
        ratios = []
        for i, date in enumerate(dates):
            base_ratio = 0.65
            
            year = date.year
            if year >= 2010:
                improvement = 1 - 0.018 * (year - 2010)
            else:
                improvement = 1
            
            noise = np.random.normal(1, 0.08)
            ratios.append(base_ratio * improvement * noise)
        
        return ratios
    
    def _simulate_median_home_price(self, dates):
        """Simule le prix médian des maisons (spécifique à la Californie)"""
        base_price = self.config["prix_m2_base"] * 150  # Pour une maison moyenne de 150m²
        
        prices = []
        for i, date in enumerate(dates):
            year = date.year
            
            # Croissance du marché immobilier californien
            if self.config["segment_immobilier"] == "premium_tech":
                growth_rate = 0.065  # Croissance très forte dans la tech
            elif self.config["segment_immobilier"] == "mixed_urban":
                growth_rate = 0.055  # Croissance forte dans les zones urbaines
            elif self.config["segment_immobilier"] == "coastal_premium":
                growth_rate = 0.050  # Croissance côtière
            else:
                growth_rate = 0.040  # Croissance modérée
            
            # Ajustements annuels basés sur des événements réels
            if 2002 <= year <= 2006:
                # Boom immobilier pré-crise
                multiplier = 1 + 0.12 * (year - 2002)
            elif 2007 <= year <= 2009:
                # Crise des subprimes - impact majeur en Californie
                multiplier = 0.70  # Forte baisse
            elif 2010 <= year <= 2019:
                # Reprise progressive avec boom tech
                multiplier = 1 + 0.10 * (year - 2010)
            elif 2020 <= year <= 2021:
                # Impact COVID-19 - marché volatile
                if "tech" in self.config["segment_immobilier"]:
                    multiplier = 1.05  # Résilience dans les zones tech
                else:
                    multiplier = 0.95
            else:
                # Reprise post-COVID avec inflation
                multiplier = 1 + 0.08 * (year - 2022)
            
            growth = 1 + growth_rate * i
            noise = np.random.normal(1, 0.15)
            prices.append(base_price * growth * multiplier * noise)
        
        return prices
    
    def _simulate_price_per_sqft(self, dates):
        """Simule le prix au pied carré"""
        base_price_sqft = self.config["prix_m2_base"] / 10.764  # Conversion m² → pieds carrés
        
        prices = []
        for i, date in enumerate(dates):
            # Suit la même tendance que le prix médian
            median_price = self._simulate_median_home_price([date])[0]
            avg_home_size = 150 * 10.764  # 150m² en pieds carrés
            prices.append(median_price / avg_home_size)
        
        return prices
    
    def _simulate_home_sales(self, dates):
        """Simule le volume des ventes immobilières"""
        base_sales = self.config["population_base"] / 120
        
        sales = []
        for i, date in enumerate(dates):
            year = date.year
            
            # Variations selon la conjoncture
            if 2002 <= year <= 2005:
                multiplier = 1 + 0.10 * (year - 2002)
            elif 2006 <= year <= 2009:
                multiplier = 0.55  # Effondrement du marché
            elif 2010 <= year <= 2019:
                multiplier = 1 + 0.08 * (year - 2010)
            elif 2020 <= year <= 2021:
                multiplier = 0.80  # Ralentissement COVID
            else:
                multiplier = 1 + 0.06 * (year - 2022)
            
            growth = 1 + 0.012 * i
            noise = np.random.normal(1, 0.18)
            sales.append(base_sales * growth * multiplier * noise)
        
        return sales
    
    def _simulate_construction_permits(self, dates):
        """Simule les permis de construction"""
        base_permits = self.config["population_base"] / 600
        
        permits = []
        for i, date in enumerate(dates):
            year = date.year
            
            if year in [2005, 2013, 2018, 2022]:
                multiplier = 1.8  # Années de forte construction
            elif year in [2008, 2011, 2020]:
                multiplier = 0.5  # Années de ralentissement
            else:
                multiplier = 1.0
            
            growth = 1 + 0.018 * i
            noise = np.random.normal(1, 0.25)
            permits.append(base_permits * growth * multiplier * noise)
        
        return permits
    
    def _simulate_vacancy_rate(self, dates):
        """Simule le taux d'inoccupation locative"""
        base_vacancy = 4.0  # 4% de base
        
        vacancies = []
        for i, date in enumerate(dates):
            year = date.year
            
            # Variations selon le marché
            if 2002 <= year <= 2006:
                rate = base_vacancy - 0.5 * (year - 2002)  # Baisse pendant le boom
            elif 2007 <= year <= 2010:
                rate = base_vacancy + 2.0  # Hausse pendant la crise
            elif 2011 <= year <= 2019:
                rate = base_vacancy - 0.3 * (year - 2011)  # Baisse progressive
            elif 2020 <= year <= 2021:
                rate = base_vacancy + 1.5  # Hausse COVID
            else:
                rate = base_vacancy - 0.2 * (year - 2022)  # Reprise
            
            noise = np.random.normal(0, 0.3)
            vacancies.append(max(1.0, rate + noise))  # Minimum 1%
        
        return vacancies
    
    def _simulate_average_rent(self, dates):
        """Simule le loyer moyen"""
        base_rent = self.config["prix_m2_base"] / 35  # Relation prix/loyer
        
        rents = []
        for i, date in enumerate(dates):
            year = date.year
            
            # Suit la tendance des prix mais avec moins de volatilité
            if 2002 <= year <= 2007:
                growth = 1 + 0.05 * (year - 2002)
            elif 2008 <= year <= 2010:
                growth = 1 - 0.02 * (year - 2008)  # Baisse modérée
            elif 2011 <= year <= 2019:
                growth = 1 + 0.04 * (year - 2011)
            elif 2020 <= year <= 2021:
                growth = 1 - 0.01  # Très légère baisse
            else:
                growth = 1 + 0.05 * (year - 2022)
            
            noise = np.random.normal(1, 0.08)
            rents.append(base_rent * growth * noise)
        
        return rents
    
    def _simulate_tech_investment(self, dates):
        """Simule l'investissement technologique"""
        base_investment = self.config["budget_base"] * 0.12
        
        multiplier = 2.5 if "technologie" in self.config["specialites"] else 0.5
        
        investment = []
        for i, date in enumerate(dates):
            year = date.year
            if year in [2000, 2005, 2010, 2015, 2020]:
                year_multiplier = 1.8
            else:
                year_multiplier = 1.0
            
            growth = 1 + 0.065 * i
            noise = np.random.normal(1, 0.20)
            investment.append(base_investment * growth * year_multiplier * multiplier * noise)
        
        return investment
    
    def _simulate_infrastructure_investment(self, dates):
        """Simule l'investissement en infrastructure"""
        base_investment = self.config["budget_base"] * 0.15
        
        investment = []
        for i, date in enumerate(dates):
            year = date.year
            if year in [2006, 2012, 2018, 2024]:
                year_multiplier = 1.9
            else:
                year_multiplier = 1.0
            
            growth = 1 + 0.045 * i
            noise = np.random.normal(1, 0.18)
            investment.append(base_investment * growth * year_multiplier * noise)
        
        return investment
    
    def _simulate_housing_investment(self, dates):
        """Simule l'investissement dans le logement"""
        base_investment = self.config["budget_base"] * 0.10
        
        multiplier = 1.3 if "residentiel" in self.config["specialites"] else 0.9
        
        investment = []
        for i, date in enumerate(dates):
            year = date.year
            if year in [2008, 2014, 2020]:
                year_multiplier = 1.6  # Années de crise du logement
            else:
                year_multiplier = 1.0
            
            growth = 1 + 0.040 * i
            noise = np.random.normal(1, 0.22)
            investment.append(base_investment * growth * year_multiplier * multiplier * noise)
        
        return investment
    
    def _simulate_green_energy_investment(self, dates):
        """Simule l'investissement dans les énergies vertes"""
        base_investment = self.config["budget_base"] * 0.08
        
        multiplier = 1.4  # La Californie est leader en énergies vertes
        
        investment = []
        for i, date in enumerate(dates):
            year = date.year
            if year >= 2010:
                # Forte croissance après les lois environnementales
                acceleration = 1 + 0.08 * (year - 2010)
            else:
                acceleration = 1.0
            
            growth = 1 + 0.050 * i
            noise = np.random.normal(1, 0.25)
            investment.append(base_investment * growth * acceleration * multiplier * noise)
        
        return investment
    
    def _simulate_tourism_investment(self, dates):
        """Simule l'investissement touristique"""
        base_investment = self.config["budget_base"] * 0.07
        
        multiplier = 1.7 if "tourisme" in self.config["specialites"] else 0.8
        
        investment = []
        for i, date in enumerate(dates):
            year = date.year
            if year in [2010, 2016, 2022]:
                year_multiplier = 1.6
            else:
                year_multiplier = 1.0
            
            growth = 1 + 0.035 * i
            noise = np.random.normal(1, 0.19)
            investment.append(base_investment * growth * year_multiplier * multiplier * noise)
        
        return investment
    
    def _simulate_agricultural_investment(self, dates):
        """Simule l'investissement agricole"""
        base_investment = self.config["budget_base"] * 0.06
        
        multiplier = 2.0 if "agriculture" in self.config["specialites"] else 0.6
        
        investment = []
        for i, date in enumerate(dates):
            year = date.year
            if year in [2012, 2015, 2021]:
                year_multiplier = 1.5  # Années de sécheresse
            else:
                year_multiplier = 1.0
            
            growth = 1 + 0.030 * i
            noise = np.random.normal(1, 0.21)
            investment.append(base_investment * growth * year_multiplier * multiplier * noise)
        
        return investment
    
    def _add_california_trends(self, df):
        """Ajoute des tendances réalistes adaptées au marché californien"""
        for i, row in df.iterrows():
            year = row['Year']
            
            # Crise des subprimes (2007-2009) - impact majeur en Californie
            if 2007 <= year <= 2009:
                df.loc[i, 'Median_Home_Price'] *= 0.70
                df.loc[i, 'Home_Sales_Volume'] *= 0.55
                df.loc[i, 'New_Construction_Permits'] *= 0.40
            
            # Boom tech (2012-2019)
            if 2012 <= year <= 2019 and "technologie" in self.config["specialites"]:
                df.loc[i, 'Median_Home_Price'] *= 1.10
                df.loc[i, 'Tech_Investment'] *= 1.8
            
            # Sécheresses californiennes (2012-2016, 2020-2022)
            if (2012 <= year <= 2016) or (2020 <= year <= 2022):
                if "agriculture" in self.config["specialites"]:
                    df.loc[i, 'Agricultural_Investment'] *= 1.6
                    df.loc[i, 'Median_Income'] *= 0.95
            
            # Lois environnementales californiennes (à partir de 2010)
            if year >= 2010:
                df.loc[i, 'Green_Energy_Investment'] *= 1.4
            
            # Impact COVID-19 (2020-2021)
            if 2020 <= year <= 2021:
                if year == 2020:
                    df.loc[i, 'Home_Sales_Volume'] *= 0.75
                    df.loc[i, 'Tourism_Investment'] *= 0.60
                else:
                    # Reprise différenciée selon les régions
                    if "technologie" in self.config["specialites"]:
                        df.loc[i, 'Median_Home_Price'] *= 1.08  # Forte reprise tech
                    else:
                        df.loc[i, 'Median_Home_Price'] *= 1.02  # Reprise modérée
            
            # Politiques de logement californiennes (à partir de 2017)
            if year >= 2017:
                df.loc[i, 'Housing_Development_Investment'] *= 1.3
                df.loc[i, 'New_Construction_Permits'] *= 1.2
            
            # Plan d'infrastructure californien (2021-2025)
            if year >= 2021:
                df.loc[i, 'Infrastructure_Investment'] *= 1.4
                df.loc[i, 'Infrastructure_Expenses'] *= 1.3
    
    def create_financial_analysis(self, df):
        """Crée une analyse complète des finances et de l'immobilier californien"""
        plt.style.use('seaborn-v0_8')
        fig = plt.figure(figsize=(20, 28))
        
        # 1. Évolution des prix immobiliers
        ax1 = plt.subplot(5, 2, 1)
        self._plot_real_estate_prices(df, ax1)
        
        # 2. Activité immobilière
        ax2 = plt.subplot(5, 2, 2)
        self._plot_real_estate_activity(df, ax2)
        
        # 3. Évolution des recettes et dépenses
        ax3 = plt.subplot(5, 2, 3)
        self._plot_revenue_expenses(df, ax3)
        
        # 4. Structure des recettes
        ax4 = plt.subplot(5, 2, 4)
        self._plot_revenue_structure(df, ax4)
        
        # 5. Marché locatif
        ax5 = plt.subplot(5, 2, 5)
        self._plot_rental_market(df, ax5)
        
        # 6. Investissements régionaux
        ax6 = plt.subplot(5, 2, 6)
        self._plot_regional_investments(df, ax6)
        
        # 7. Démographie et revenus
        ax7 = plt.subplot(5, 2, 7)
        self._plot_demography_income(df, ax7)
        
        # 8. Dette et équilibre budgétaire
        ax8 = plt.subplot(5, 2, 8)
        self._plot_debt_budget(df, ax8)
        
        # 9. Construction et développement
        ax9 = plt.subplot(5, 2, 9)
        self._plot_construction_development(df, ax9)
        
        # 10. Investissements sectoriels
        ax10 = plt.subplot(5, 2, 10)
        self._plot_sectorial_investments(df, ax10)
        
        plt.suptitle(f'Financial and Real Estate Analysis of {self.region}, California ({self.start_year}-{self.end_year})', 
                    fontsize=16, fontweight='bold')
        plt.tight_layout()
        plt.savefig(f'{self.region.replace(" ", "_").lower()}_california_analysis.png', dpi=300, bbox_inches='tight')
        plt.show()
        
        # Générer les insights
        self._generate_california_insights(df)
    
    def _plot_real_estate_prices(self, df, ax):
        """Plot de l'évolution des prix immobiliers"""
        ax.plot(df['Year'], df['Median_Home_Price']/1000, label='Median Home Price', 
               linewidth=3, color='#FF6B6B', alpha=0.8)
        
        ax.set_title('Median Home Price Evolution (Thousand $)', fontsize=12, fontweight='bold')
        ax.set_ylabel('Price (Thousand $)')
        ax.grid(True, alpha=0.3)
        
        # Ajouter des annotations pour les événements marquants
        ax.annotate('Subprime Crisis', xy=(2008, df.loc[df['Year'] == 2008, 'Median_Home_Price'].values[0]/1000), 
                   xytext=(2008, df.loc[df['Year'] == 2008, 'Median_Home_Price'].values[0]/1000 * 0.7),
                   arrowprops=dict(arrowstyle='->', color='red'))
        
        ax.annotate('Tech Boom', xy=(2015, df.loc[df['Year'] == 2015, 'Median_Home_Price'].values[0]/1000), 
                   xytext=(2015, df.loc[df['Year'] == 2015, 'Median_Home_Price'].values[0]/1000 * 1.3),
                   arrowprops=dict(arrowstyle='->', color='green'))
    
    def _plot_real_estate_activity(self, df, ax):
        """Plot de l'activité immobilière"""
        ax.bar(df['Year'], df['Home_Sales_Volume'], label='Home Sales', 
              color='#4ECDC4', alpha=0.7)
        
        ax.set_title('Real Estate Market Activity', fontsize=12, fontweight='bold')
        ax.set_ylabel('Home Sales Volume', color='#4ECDC4')
        ax.tick_params(axis='y', labelcolor='#4ECDC4')
        ax.grid(True, alpha=0.3, axis='y')
        
        ax2 = ax.twinx()
        ax2.plot(df['Year'], df['Price_per_Sqft'], label='Price per Sqft', 
                linewidth=2, color='#FF6B6B')
        ax2.set_ylabel('Price per Sqft ($)', color='#FF6B6B')
        ax2.tick_params(axis='y', labelcolor='#FF6B6B')
        
        lines1, labels1 = ax.get_legend_handles_labels()
        lines2, labels2 = ax2.get_legend_handles_labels()
        ax.legend(lines1 + lines2, labels1 + labels2, loc='upper left')
    
    def _plot_revenue_expenses(self, df, ax):
        """Plot de l'évolution des recettes et dépenses"""
        ax.plot(df['Year'], df['Total_Revenue'], label='Total Revenue', 
               linewidth=2, color='#4ECDC4', alpha=0.8)
        ax.plot(df['Year'], df['Total_Expenses'], label='Total Expenses', 
               linewidth=2, color='#FF6B6B', alpha=0.8)
        
        ax.set_title('Revenue and Expenses Evolution (M$)', 
                    fontsize=12, fontweight='bold')
        ax.set_ylabel('Amount (M$)')
        ax.legend()
        ax.grid(True, alpha=0.3)
    
    def _plot_revenue_structure(self, df, ax):
        """Plot de la structure des recettes"""
        years = df['Year']
        width = 0.8
        
        bottom = np.zeros(len(years))
        categories = ['Property_Tax_Revenue', 'State_Federal_Funding', 'Business_Tax_Revenue', 'Other_Revenue']
        colors = ['#4ECDC4', '#FF6B6B', '#45B7D1', '#F9A602']
        labels = ['Property Tax', 'Govt Funding', 'Business Tax', 'Other Revenue']
        
        for i, category in enumerate(categories):
            ax.bar(years, df[category], width, label=labels[i], bottom=bottom, color=colors[i])
            bottom += df[category]
        
        ax.set_title('Revenue Structure (M$)', fontsize=12, fontweight='bold')
        ax.set_ylabel('Amount (M$)')
        ax.legend()
        ax.grid(True, alpha=0.3, axis='y')
    
    def _plot_rental_market(self, df, ax):
        """Plot du marché locatif"""
        ax.plot(df['Year'], df['Average_Rent'], label='Average Rent', 
               linewidth=2, color='#45B7D1', alpha=0.8)
        
        ax.set_title('Rental Market Analysis', fontsize=12, fontweight='bold')
        ax.set_ylabel('Average Rent ($)', color='#45B7D1')
        ax.tick_params(axis='y', labelcolor='#45B7D1')
        ax.grid(True, alpha=0.3)
        
        ax2 = ax.twinx()
        ax2.plot(df['Year'], df['Rental_Vacancy_Rate'], label='Vacancy Rate', 
                linewidth=2, color='#FF6B6B', alpha=0.8)
        ax2.set_ylabel('Vacancy Rate (%)', color='#FF6B6B')
        ax2.tick_params(axis='y', labelcolor='#FF6B6B')
        
        lines1, labels1 = ax.get_legend_handles_labels()
        lines2, labels2 = ax2.get_legend_handles_labels()
        ax.legend(lines1 + lines2, labels1 + labels2, loc='upper left')
    
    def _plot_regional_investments(self, df, ax):
        """Plot des investissements régionaux"""
        ax.plot(df['Year'], df['Tech_Investment'], label='Technology', 
               linewidth=2, color='#4ECDC4', alpha=0.8)
        ax.plot(df['Year'], df['Infrastructure_Investment'], label='Infrastructure', 
               linewidth=2, color='#FF6B6B', alpha=0.8)
        ax.plot(df['Year'], df['Housing_Development_Investment'], label='Housing', 
               linewidth=2, color='#45B7D1', alpha=0.8)
        ax.plot(df['Year'], df['Green_Energy_Investment'], label='Green Energy', 
               linewidth=2, color='#228B22', alpha=0.8)
        
        ax.set_title('Regional Investments Distribution (M$)', fontsize=12, fontweight='bold')
        ax.set_ylabel('Amount (M$)')
        ax.legend()
        ax.grid(True, alpha=0.3)
    
    def _plot_demography_income(self, df, ax):
        """Plot de la démographie et des revenus"""
        ax.plot(df['Year'], df['Population']/1000, label='Population', 
               linewidth=2, color='#4ECDC4', alpha=0.8)
        
        ax.set_title('Demography and Income Trends', fontsize=12, fontweight='bold')
        ax.set_ylabel('Population (Thousand)', color='#4ECDC4')
        ax.tick_params(axis='y', labelcolor='#4ECDC4')
        ax.grid(True, alpha=0.3)
        
        ax2 = ax.twinx()
        ax2.plot(df['Year'], df['Median_Income']/1000, label='Median Income', 
                linewidth=2, color='#FF6B6B', alpha=0.8)
        ax2.set_ylabel('Median Income (Thousand $)', color='#FF6B6B')
        ax2.tick_params(axis='y', labelcolor='#FF6B6B')
        
        lines1, labels1 = ax.get_legend_handles_labels()
        lines2, labels2 = ax2.get_legend_handles_labels()
        ax.legend(lines1 + lines2, labels1 + labels2, loc='upper left')
    
    def _plot_debt_budget(self, df, ax):
        """Plot de la dette et de l'équilibre budgétaire"""
        ax.bar(df['Year'], df['Regional_Debt'], label='Regional Debt (M$)', 
              color='#4ECDC4', alpha=0.7)
        
        ax.set_title('Regional Debt and Budget Balance', fontsize=12, fontweight='bold')
        ax.set_ylabel('Debt (M$)', color='#4ECDC4')
        ax.tick_params(axis='y', labelcolor='#4ECDC4')
        ax.grid(True, alpha=0.3, axis='y')
        
        ax2 = ax.twinx()
        ax2.plot(df['Year'], df['Budget_Surplus_Deficit'], label='Budget Balance', 
                linewidth=3, color='#FF6B6B')
        ax2.set_ylabel('Budget Balance (M$)', color='#FF6B6B')
        ax2.tick_params(axis='y', labelcolor='#FF6B6B')
        
        lines1, labels1 = ax.get_legend_handles_labels()
        lines2, labels2 = ax2.get_legend_handles_labels()
        ax.legend(lines1 + lines2, labels1 + labels2, loc='upper left')
    
    def _plot_construction_development(self, df, ax):
        """Plot de la construction et du développement"""
        ax.bar(df['Year'], df['New_Construction_Permits'], label='Construction Permits', 
              color='#F9A602', alpha=0.7)
        
        ax.set_title('Construction and Development Activity', fontsize=12, fontweight='bold')
        ax.set_ylabel('New Construction Permits', color='#F9A602')
        ax.tick_params(axis='y', labelcolor='#F9A602')
        ax.grid(True, alpha=0.3, axis='y')
        
        ax2 = ax.twinx()
        ax2.plot(df['Year'], df['Housing_Development_Investment'], label='Housing Investment', 
                linewidth=2, color='#FF6B6B')
        ax2.set_ylabel('Housing Investment (M$)', color='#FF6B6B')
        ax2.tick_params(axis='y', labelcolor='#FF6B6B')
        
        lines1, labels1 = ax.get_legend_handles_labels()
        lines2, labels2 = ax2.get_legend_handles_labels()
        ax.legend(lines1 + lines2, labels1 + labels2, loc='upper left')
    
    def _plot_sectorial_investments(self, df, ax):
        """Plot des investissements sectoriels"""
        years = df['Year']
        width = 0.8
        
        bottom = np.zeros(len(years))
        categories = ['Tech_Investment', 'Infrastructure_Investment', 
                     'Housing_Development_Investment', 'Green_Energy_Investment',
                     'Tourism_Investment', 'Agricultural_Investment']
        
        colors = ['#4ECDC4', '#FF6B6B', '#45B7D1', '#228B22', '#F9A602', '#6A0572']
        labels = ['Technology', 'Infrastructure', 'Housing', 'Green Energy', 'Tourism', 'Agriculture']
        
        for i, category in enumerate(categories):
            ax.bar(years, df[category], width, label=labels[i], bottom=bottom, color=colors[i])
            bottom += df[category]
        
        ax.set_title('Sectorial Investments Distribution (M$)', fontsize=12, fontweight='bold')
        ax.set_ylabel('Amount (M$)')
        ax.legend()
        ax.grid(True, alpha=0.3, axis='y')
    
    def _generate_california_insights(self, df):
        """Génère des insights analytiques adaptés au marché californien"""
        print(f"🌉 CALIFORNIA REAL ESTATE INSIGHTS - {self.region}")
        print("=" * 65)
        
        # 1. Statistiques de base
        print("\n1. 📈 KEY STATISTICS:")
        avg_home_price = df['Median_Home_Price'].mean()
        avg_income = df['Median_Income'].mean()
        avg_rent = df['Average_Rent'].mean()
        price_to_income_ratio = avg_home_price / avg_income
        
        print(f"Average median home price: ${avg_home_price:,.0f}")
        print(f"Average median income: ${avg_income:,.0f}")
        print(f"Average rent: ${avg_rent:.0f}")
        print(f"Price-to-income ratio: {price_to_income_ratio:.1f}")
        
        # 2. Croissance immobilière
        print("\n2. 📊 REAL ESTATE GROWTH:")
        price_growth = ((df['Median_Home_Price'].iloc[-1] / 
                        df['Median_Home_Price'].iloc[0]) - 1) * 100
        population_growth = ((df['Population'].iloc[-1] / 
                             df['Population'].iloc[0]) - 1) * 100
        
        print(f"Home price growth ({self.start_year}-{self.end_year}): {price_growth:.1f}%")
        print(f"Population growth ({self.start_year}-{self.end_year}): {population_growth:.1f}%")
        
        # 3. Accessibilité du logement
        print("\n3. 🏠 HOUSING AFFORDABILITY:")
        current_price = df['Median_Home_Price'].iloc[-1]
        current_income = df['Median_Income'].iloc[-1]
        current_ratio = current_price / current_income
        
        affordability_status = "Critical" if current_ratio > 8 else "Severe" if current_ratio > 6 else "Moderate" if current_ratio > 4 else "Good"
        print(f"Current price-to-income ratio: {current_ratio:.1f} ({affordability_status})")
        
        # 4. Marché locatif
        print("\n4. 🏢 RENTAL MARKET:")
        current_vacancy = df['Rental_Vacancy_Rate'].iloc[-1]
        rent_growth = ((df['Average_Rent'].iloc[-1] / df['Average_Rent'].iloc[0]) - 1) * 100
        
        print(f"Current vacancy rate: {current_vacancy:.1f}%")
        print(f"Rent growth ({self.start_year}-{self.end_year}): {rent_growth:.1f}%")
        
        # 5. Spécificités régionales
        print(f"\n5. 🌟 {self.region.upper()} SPECIFICS:")
        print(f"Region type: {self.config['type']}")
        print(f"Specializations: {', '.join(self.config['specialites'])}")
        print(f"Major cities: {', '.join(self.config['major_cities'])}")
        print(f"Real estate segment: {self.config['segment_immobilier']}")
        
        # 6. Événements marquants du marché californien
        print("\n6. 📅 KEY CALIFORNIA REAL ESTATE EVENTS:")
        print("• 2002-2006: Housing bubble and speculation")
        print("• 2007-2009: Subprime mortgage crisis - major impact in CA")
        print("• 2010-2012: Foreclosure crisis and market bottom")
        print("• 2012-2019: Tech boom driving prices in Bay Area")
        print("• 2012-2016: Major drought affecting agricultural regions")
        print("• 2017-present: Housing crisis and policy responses")
        print("• 2020-2021: COVID-19 pandemic and market shifts")
        print("• 2021-present: Inflation and interest rate impacts")
        
        # 7. Recommandations stratégiques
        print("\n7. 💡 STRATEGIC RECOMMENDATIONS:")
        if "technologie" in self.config["specialites"]:
            print("• Develop tech infrastructure and innovation hubs")
            print("• Address housing affordability for tech workers")
        if "agriculture" in self.config["specialites"]:
            print("• Invest in water management and sustainable agriculture")
            print("• Diversify economic base beyond agriculture")
        if "tourisme" in self.config["specialites"]:
            print("• Enhance tourism infrastructure and experiences")
            print("• Develop year-round tourism offerings")
        
        print("• Increase housing supply through smart development")
        print("• Invest in public transportation and infrastructure")
        print("• Promote sustainable and green building practices")
        print("• Address water and environmental challenges")
        print("• Support small businesses and economic diversification")

def main():
    """Fonction principale pour la Californie"""
    # Liste des régions de Californie
    regions = ["Bay Area", "Los Angeles", "San Diego", "Sacramento", "Central Valley", "Inland Empire"]
    
    print("🌉 CALIFORNIA REAL ESTATE ANALYSIS - MAJOR REGIONS (2002-2025)")
    print("=" * 70)
    
    # Demander à l'utilisateur de choisir une région
    print("Available regions:")
    for i, region in enumerate(regions, 1):
        print(f"{i}. {region}")
    
    try:
        choice = int(input("\nSelect the region number to analyze: "))
        if choice < 1 or choice > len(regions):
            raise ValueError
        selected_region = regions[choice-1]
    except (ValueError, IndexError):
        print("Invalid choice. Defaulting to Bay Area.")
        selected_region = "Bay Area"
    
    # Initialiser l'analyseur
    analyzer = CaliforniaRealEstateAnalyzer(selected_region)
    
    # Générer les données
    real_estate_data = analyzer.generate_financial_data()
    
    # Sauvegarder les données
    output_file = f'{selected_region.replace(" ", "_").lower()}_california_data_2002_2025.csv'
    real_estate_data.to_csv(output_file, index=False)
    print(f"💾 Data saved: {output_file}")
    
    # Aperçu des données
    print("\n👀 Data preview:")
    print(real_estate_data[['Year', 'Population', 'Median_Home_Price', 'Home_Sales_Volume', 'Total_Revenue']].head())
    
    # Créer l'analyse
    print("\n📈 Creating California real estate analysis...")
    analyzer.create_financial_analysis(real_estate_data)
    
    print(f"\n✅ Analysis of {selected_region}, California completed!")
    print(f"📊 Period: {analyzer.start_year}-{analyzer.end_year}")
    print("🏠 Data: Demographics, real estate market, investments, regional economics")

if __name__ == "__main__":
    main()