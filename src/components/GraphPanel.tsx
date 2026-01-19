import { motion } from 'motion/react';
import { useEffect, useState } from 'react';
import { LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer } from 'recharts';

interface GraphPanelProps {
  rulScore: number;
  engineValue: number;
}

export function GraphPanel({ rulScore, engineValue }: GraphPanelProps) {
  const [data, setData] = useState(() => {
    return Array.from({ length: 10 }, (_, i) => ({
      time: `T-${10 - i}`,
      rul: 85 + Math.random() * 10,
      engine: 3000 + Math.random() * 400,
    }));
  });

  useEffect(() => {
    const interval = setInterval(() => {
      setData((prevData) => {
        const newData = [...prevData.slice(1)];
        newData.push({
          time: `T-${Date.now() % 100}`,
          rul: rulScore + (Math.random() - 0.5) * 5,
          engine: engineValue + (Math.random() - 0.5) * 100,
        });
        return newData;
      });
    }, 3000);

    return () => clearInterval(interval);
  }, [rulScore, engineValue]);

  return (
    <motion.div
      className="bg-gradient-to-br from-purple-950/40 to-black/60 backdrop-blur-sm border border-purple-500/30 rounded-lg p-6"
      initial={{ opacity: 0, y: 20 }}
      animate={{ opacity: 1, y: 0 }}
      transition={{ duration: 0.5, delay: 0.3 }}
    >
      <h3 className="text-purple-400 text-sm mb-6 uppercase tracking-wider">
        Performance Analysis
      </h3>
      <ResponsiveContainer width="100%" height={400}>
        <LineChart data={data}>
          <CartesianGrid strokeDasharray="3 3" stroke="rgba(168, 85, 247, 0.1)" />
          <XAxis 
            dataKey="time" 
            stroke="rgba(216, 180, 254, 0.5)"
            style={{ fontSize: '12px' }}
          />
          <YAxis 
            yAxisId="left"
            stroke="rgba(216, 180, 254, 0.5)"
            style={{ fontSize: '12px' }}
          />
          <YAxis 
            yAxisId="right"
            orientation="right"
            stroke="rgba(147, 51, 234, 0.5)"
            style={{ fontSize: '12px' }}
          />
          <Tooltip 
            contentStyle={{
              backgroundColor: 'rgba(0, 0, 0, 0.9)',
              border: '1px solid rgba(168, 85, 247, 0.3)',
              borderRadius: '8px',
              color: '#e9d5ff'
            }}
          />
          <Legend 
            wrapperStyle={{
              color: '#d8b4fe'
            }}
          />
          <Line 
            yAxisId="left"
            type="monotone" 
            dataKey="rul" 
            stroke="#d8b4fe" 
            strokeWidth={2}
            dot={{ fill: '#d8b4fe', r: 3 }}
            name="RUL Score (%)"
          />
          <Line 
            yAxisId="right"
            type="monotone" 
            dataKey="engine" 
            stroke="#9333ea" 
            strokeWidth={2}
            dot={{ fill: '#9333ea', r: 3 }}
            name="Engine (RPM)"
          />
        </LineChart>
      </ResponsiveContainer>
    </motion.div>
  );
}
