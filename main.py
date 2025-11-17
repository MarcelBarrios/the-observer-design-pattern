from abc import ABC, abstractmethod

class Subject(ABC):
    """
    Abstract base class for the Subject (Publisher).
    Defines the interface for registering, removing, and notifying observers.
    """
    @abstractmethod
    def registerObserver(self, observer):
        pass
    
    @abstractmethod
    def removeObserver(self, observer):
        pass
    
    @abstractmethod
    def notifyObservers(self):
        pass
    
# The observer class is implemented by all observers,
# so they all have to implemented the update() method. Here
# we're following Mary and Sue's lead and 
# passing the measurements to the observers.
class Observer(ABC):
    """
    Abstract base class for the Observer (Subscriber).
    Defines the update interface for objects that should be notified.
    """
    @abstractmethod
    def update(self, temp, humidity, pressure):
        pass

# WeatherData now implements the subject interface.
class WeatherData(Subject):
    """
    The Concrete Subject. It tracks weather data and notifies
    observers when it changes.
    """
    
    def __init__(self):        
        self.observers = []
        self.temperature = 0
        self.humidity = 0
        self.pressure = 0
    
    
    def registerObserver(self, observer):
        # When an observer registers, we just 
        # add it to the end of the list.
        self.observers.append(observer)
        
    def removeObserver(self, observer):
        # When an observer wants to un-register,
        # we just take it off the list.
        if observer in self.observers:
            self.observers.remove(observer)
    
    def notifyObservers(self):
        # We notify the observers when we get updated measurements 
        # from the Weather Station.
        for ob in self.observers:
            ob.update(self.temperature, self.humidity, self.pressure)
    
    def measurementsChanged(self):
        """Called when new measurements are available."""
        self.notifyObservers()
    
    def setMeasurements(self, temperature, humidity, pressure):
        """
        This method is called by the "physical" weather station
        to update its data.
        """
        self.temperature = temperature
        self.humidity = humidity
        self.pressure = pressure
        
        self.measurementsChanged()
    
    # other WeatherData methods here.

class CurrentConditionsDisplay(Observer):
    """
    Concrete Observer. Displays the current temperature and humidity.
    """
    
    def __init__(self, weatherData):        
        self.temperature = 0
        self.humidity = 0
        self.pressure = 0
        
        self.weatherData = weatherData # save the ref in an attribute.
        weatherData.registerObserver(self) # register the observer 
                                           # so it gets data updates.
                                           
    def update(self, temperature, humidity, pressure):
        # *** Typo fixed here ***
        self.temperature = temperature 
        self.humidity = humidity
        self.pressure = pressure
        self.display()
        
    def display(self):
        # *** Typo fixed here ***
        print(f"Current conditions: {self.temperature}F degrees and {self.humidity}[%] humidity")

# --- TODO: implement StatisticsDisplay class and ForecastDisplay class. ---

class StatisticsDisplay(Observer):
    """
    Concrete Observer. Tracks and displays min/max/avg temperature.
    """
    
    def __init__(self, weatherData):
        self.num_readings = 0
        self.temp_sum = 0.0
        self.max_temp = -float('inf')
        self.min_temp = float('inf')
        
        self.weatherData = weatherData
        weatherData.registerObserver(self) # Self-register

    def update(self, temperature, humidity, pressure):
        self.temp_sum += temperature
        self.num_readings += 1
        
        if temperature > self.max_temp:
            self.max_temp = temperature
        
        if temperature < self.min_temp:
            self.min_temp = temperature
            
        self.display()

    def display(self):
        avg_temp = self.temp_sum / self.num_readings if self.num_readings > 0 else 0
        print(f"Avg/Max/Min temperature = {avg_temp:.1f}F / {self.max_temp:.1f}F / {self.min_temp:.1f}F")

class ForecastDisplay(Observer):
    """
    Concrete Observer. Calculates and displays a simple weather forecast.
    """
    
    def __init__(self, weatherData):
        self.forecast_temp = 0.0
        self.forecast_humidity = 0.0
        self.forecast_pressure = 0.0
        
        self.weatherData = weatherData
        weatherData.registerObserver(self) # Self-register

    def update(self, temperature, humidity, pressure):
        # Calculate forecast using the provided formulas
        self.forecast_temp = temperature + 0.11 * humidity + 0.2 * pressure
        self.forecast_humidity = humidity - 0.9 * humidity
        self.forecast_pressure = pressure + 0.1 * temperature - 0.21 * pressure
        
        self.display()

    def display(self):
        print(f"Forecast: {self.forecast_temp:.2f}F, {self.forecast_humidity:.2f}% humidity, {self.forecast_pressure:.2f} pressure")
        
    
class WeatherStation:
    def main(self):
        weather_data = WeatherData()
        current_display = CurrentConditionsDisplay(weather_data)
        
        # --- TODO: Create two objects from StatisticsDisplay class and ForecastDisplay class. ---
        # (Registration is handled in the constructor of each class)
        
        statistics_display = StatisticsDisplay(weather_data)
        forecast_display = ForecastDisplay(weather_data)
        
        # --- End of TODO ---
        
        print("--- Weather Update 1 ---")
        weather_data.setMeasurements(80, 65, 30.4)
        
        print("\n--- Weather Update 2 ---")
        weather_data.setMeasurements(82, 70, 29.2)
        
        print("\n--- Weather Update 3 ---")
        weather_data.setMeasurements(78, 90, 29.2)
        
        # un-register the 'current_display' observer
        print("\n--- Removing Current Conditions Display ---")
        weather_data.removeObserver(current_display)
        
        print("\n--- Weather Update 4 (Current Conditions should not print) ---")
        weather_data.setMeasurements(120, 100, 1000)
    
        

if __name__ == "__main__":
    w = WeatherStation()
    w.main()