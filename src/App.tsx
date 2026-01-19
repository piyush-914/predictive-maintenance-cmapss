import { useState } from 'react';
import { StarField } from './components/StarField';
import { MetricBox } from './components/MetricBox';
import { HealthScoreBox } from './components/HealthScoreBox';
import { SensorInputForm, SensorData } from './components/SensorInputForm';

export default function App() {
  const [rulScore, setRulScore] = useState(0);
  const [healthScore, setHealthScore] = useState(0);

  const handleSensorSubmit = async (data: SensorData) => {
    // TODO: Replace with actual backend API call
    // Example:
    // const response = await fetch('/api/predict', {
    //   method: 'POST',
    //   headers: { 'Content-Type': 'application/json' },
    //   body: JSON.stringify(data)
    // });
    // const result = await response.json();
    // setRulScore(result.rul);
    // setHealthScore(result.healthScore);
    
    console.log('Sensor data submitted:', data);
  };

  return (
    <div className="relative min-h-screen bg-black overflow-hidden">
      <StarField />
      
      <div className="relative z-10 container mx-auto px-6 py-8">
        <header className="mb-8">
          <h1 className="text-4xl font-bold text-purple-300 mb-2">
            Space Operations Dashboard
          </h1>
          <p className="text-purple-400/70">
            Real-time monitoring and analysis
          </p>
        </header>

        {/* Output Metrics */}
        <div className="grid grid-cols-1 md:grid-cols-2 gap-6 mb-6">
          <MetricBox
            title="RUL Score"
            value={rulScore.toFixed(1)}
            unit="cycles"
            subtitle="Remaining Useful Life"
          />
          <HealthScoreBox score={healthScore} />
        </div>

        {/* Input Form */}
        <SensorInputForm onSubmit={handleSensorSubmit} />
      </div>
    </div>
  );
}