class Economy:
	"""Stores global item base values."""
	def __init__(self, base_values=None, min_value=1):
		if base_values is None:
			base_values = {}
		
		self.base_values = base_values
		
		self.min_value = min_value
		
	def set_base_value(self, item_id, base_value):
		self.base_values[item_id] = base_value
		
	def get_base_value(self, item_id):
		return self.base_values.get(item_id, 0)
		
	def get_value(self, item_id, modifier=0):
		base_value = self.get_base_value(item_id)
		
		value = base_value + (base_value * modifier // 100)
		
		return max(self.min_value, value)
		
class SubEconomy:
	"""Stores inventory and local price modifiers."""
	def __init__(self, economy, inventory=None, modifiers=None):
		self.economy = economy
		
		if inventory is None:
			inventory = {}
			
		if modifiers is None:
			modifiers = {}
			
		self.inventory = inventory
		self.modifiers = modifiers
		
	def get_modifier(self, item_id):
		return self.modifiers.get(item_id, 0)
		
	def set_modifier(self, item_id, modifier):
		self.modifiers[item_id] = modifier
		
	def change_modifier(self, item_id, amount):
		self.modifiers[item_id] = self.get_modifier(item_id) + amount
		
	def get_value(self, item_id):
		modifier = self.get_modifier(item_id)
		
		return self.economy.get_value(item_id, modifier)
		
	def get_quantity(self, item_id):
		return self.inventory.get(item_id, 0)
		
	def set_quantity(self, item_id, quantity):
		self.inventory[item_id] = max(0, quantity)
		
	def add_item(self, item_id, quantity=1):
		self.inventory[item_id] = self.get_quantity(item_id) + quantity
		
	def remove_item(self, item_id, quantity=1):
		if self.get_quantity(item_id) < quantity:
			return False
			
		self.inventory[item_id] -= quantity
		
		return True
		
	def has_item(self, item_id, quantity=1):
		return self.get_quantity(item_id) >= quantity
		
	def get_items(self):
		return self.inventory.items()