import numpy as np
from collections import defaultdict


class AnomalyDetector:
    def __init__(self, transactions, threshold=2.0):
        self.transactions = transactions
        self.threshold = threshold

    def get_category_stats(self):
        stats = defaultdict(lambda: {'amounts': []})
        
        expenses = self.transactions.filter(type='expense', status='paid').select_related('category')
        
        for t in expenses:
            cat_name = t.category.name if t.category else 'Uncategorized'
            stats[cat_name]['amounts'].append(float(t.amount))
        
        result = {}
        for cat_name, data in stats.items():
            amounts = data['amounts']
            if len(amounts) >= 5:
                mean = np.mean(amounts)
                std = np.std(amounts)
                result[cat_name] = {
                    'mean': round(mean, 2),
                    'std': round(std, 2) if std > 0 else 1,
                    'count': len(amounts),
                    'min': min(amounts),
                    'max': max(amounts)
                }
        
        return result

    def detect_outliers(self):
        stats = self.get_category_stats()
        anomalies = []
        
        expenses = self.transactions.filter(type='expense', status='paid').select_related('category')
        
        for t in expenses:
            cat_name = t.category.name if t.category else 'Uncategorized'
            
            if cat_name in stats:
                cat_stats = stats[cat_name]
                amount = float(t.amount)
                
                z_score = (amount - cat_stats['mean']) / cat_stats['std']
                
                if abs(z_score) > self.threshold:
                    severity = 'high' if abs(z_score) > 3 else 'medium'
                    
                    anomalies.append({
                        'transaction_id': t.id,
                        'description': t.description,
                        'amount': amount,
                        'category': cat_name,
                        'z_score': round(z_score, 2),
                        'severity': severity,
                        'expected_range': f"R$ {cat_stats['mean'] - cat_stats['std']:.2f} - R$ {cat_stats['mean'] + cat_stats['std']:.2f}",
                        'date': t.date.isoformat()
                    })
        
        return sorted(anomalies, key=lambda x: abs(x['z_score']), reverse=True)