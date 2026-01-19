import { motion } from 'motion/react';
import { ArrowRight } from 'lucide-react';
import { useState } from 'react';

export interface SensorData {
  engineId: string;
  cycleNumber: string;
  op1: string;
  op2: string;
  op3: string;
  s1: string;
  s2: string;
  s3: string;
  s4: string;
  s5: string;
  s6: string;
  s7: string;
  s8: string;
  s9: string;
  s10: string;
  s11: string;
  s12: string;
  s13: string;
  s14: string;
  s15: string;
  s16: string;
  s17: string;
  s18: string;
  s19: string;
  s20: string;
  s21: string;
}

interface SensorInputFormProps {
  onSubmit: (data: SensorData) => void;
}

export function SensorInputForm({ onSubmit }: SensorInputFormProps) {
  const [formData, setFormData] = useState<SensorData>({
    engineId: '',
    cycleNumber: '',
    op1: '',
    op2: '',
    op3: '',
    s1: '', s2: '', s3: '', s4: '', s5: '', s6: '', s7: '',
    s8: '', s9: '', s10: '', s11: '', s12: '', s13: '', s14: '',
    s15: '', s16: '', s17: '', s18: '', s19: '', s20: '', s21: '',
  });

  const handleChange = (field: keyof SensorData, value: string) => {
    setFormData(prev => ({ ...prev, [field]: value }));
  };

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault();
    onSubmit(formData);
  };

  const inputClass = "bg-black/40 border border-purple-500/30 rounded px-3 py-2 text-purple-200 placeholder-purple-400/30 focus:outline-none focus:border-purple-400/50 transition-colors text-sm w-full";
  const labelClass = "text-purple-400/70 text-xs mb-1 block";

  return (
    <motion.div
      className="bg-gradient-to-br from-purple-950/40 to-black/60 backdrop-blur-sm border border-purple-500/30 rounded-lg p-6"
      initial={{ opacity: 0, y: 20 }}
      animate={{ opacity: 1, y: 0 }}
      transition={{ duration: 0.5 }}
    >
      <h3 className="text-purple-400 text-sm mb-4 uppercase tracking-wider">
        Engine Sensor Input - FD001
      </h3>
      
      <form onSubmit={handleSubmit} className="space-y-6">
        {/* Engine ID and Cycle */}
        <div className="grid grid-cols-2 gap-4">
          <div>
            <label className={labelClass}>Engine ID (unitless)</label>
            <input
              type="text"
              value={formData.engineId}
              onChange={(e) => handleChange('engineId', e.target.value)}
              placeholder="unitless"
              className={inputClass}
            />
          </div>
          <div>
            <label className={labelClass}>Cycle Number (cycles)</label>
            <input
              type="text"
              value={formData.cycleNumber}
              onChange={(e) => handleChange('cycleNumber', e.target.value)}
              placeholder="cycles"
              className={inputClass}
            />
          </div>
        </div>

        {/* Operational Settings */}
        <div>
          <h4 className="text-purple-300 text-xs mb-2 uppercase tracking-wider">Operational Settings</h4>
          <div className="grid grid-cols-3 gap-4">
            <div>
              <label className={labelClass}>Operational Setting 1 (unitless)</label>
              <input
                type="text"
                value={formData.op1}
                onChange={(e) => handleChange('op1', e.target.value)}
                placeholder="unitless"
                className={inputClass}
              />
            </div>
            <div>
              <label className={labelClass}>Operational Setting 2 (Mach)</label>
              <input
                type="text"
                value={formData.op2}
                onChange={(e) => handleChange('op2', e.target.value)}
                placeholder="Mach"
                className={inputClass}
              />
            </div>
            <div>
              <label className={labelClass}>Operational Setting 3 (%)</label>
              <input
                type="text"
                value={formData.op3}
                onChange={(e) => handleChange('op3', e.target.value)}
                placeholder="%"
                className={inputClass}
              />
            </div>
          </div>
        </div>

        {/* Sensors */}
        <div>
          <h4 className="text-purple-300 text-xs mb-2 uppercase tracking-wider">Sensor Readings</h4>
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-3">
            {Array.from({ length: 21 }, (_, i) => {
              const sensorNum = i + 1;
              const sensorKey = `s${sensorNum}` as keyof SensorData;
              const sensorLabels: { [key: string]: string } = {
                s1: 'Fan inlet temperature (°R)',
                s2: 'LPC outlet temperature (°R)',
                s3: 'HPC outlet temperature (°R)',
                s4: 'LPT outlet temperature (°R)',
                s5: 'Fan inlet pressure (psia)',
                s6: 'Bypass duct pressure (psia)',
                s7: 'HPC outlet pressure (psia)',
                s8: 'Physical fan speed (rpm)',
                s9: 'Physical core speed (rpm)',
                s10: 'Engine pressure ratio (unitless)',
                s11: 'HPC static pressure (psia)',
                s12: 'Fuel flow ratio (lbm/s)',
                s13: 'Fan speed (rpm)',
                s14: 'Core speed (rpm)',
                s15: 'Bypass ratio (unitless)',
                s16: 'Burner fuel–air ratio (unitless)',
                s17: 'Bleed enthalpy (BTU/lbm)',
                s18: 'Required fan speed (rpm)',
                s19: 'Required core speed (rpm)',
                s20: 'Static pressure (psia)',
                s21: 'Burner pressure (psia)',
              };
              
              const sensorUnits: { [key: string]: string } = {
                s1: '°R',
                s2: '°R',
                s3: '°R',
                s4: '°R',
                s5: 'psia',
                s6: 'psia',
                s7: 'psia',
                s8: 'rpm',
                s9: 'rpm',
                s10: 'unitless',
                s11: 'psia',
                s12: 'lbm/s',
                s13: 'rpm',
                s14: 'rpm',
                s15: 'unitless',
                s16: 'unitless',
                s17: 'BTU/lbm',
                s18: 'rpm',
                s19: 'rpm',
                s20: 'psia',
                s21: 'psia',
              };
              
              return (
                <div key={sensorKey}>
                  <label className={labelClass}>
                    {sensorLabels[sensorKey]}
                  </label>
                  <input
                    type="text"
                    value={formData[sensorKey]}
                    onChange={(e) => handleChange(sensorKey, e.target.value)}
                    placeholder={sensorUnits[sensorKey]}
                    className={inputClass}
                  />
                </div>
              );
            })}
          </div>
        </div>

        <motion.button
          type="submit"
          className="w-full bg-purple-600/30 border border-purple-500/50 rounded px-6 py-3 text-purple-200 hover:bg-purple-600/50 transition-colors flex items-center justify-center gap-2"
          whileHover={{ scale: 1.02 }}
          whileTap={{ scale: 0.98 }}
        >
          <span>Calculate RUL</span>
          <ArrowRight className="w-4 h-4" />
        </motion.button>
      </form>
    </motion.div>
  );
}