import { motion } from 'motion/react';

interface MetricBoxProps {
  title: string;
  value: string;
  unit: string;
  subtitle: string;
}

export function MetricBox({ title, value, unit, subtitle }: MetricBoxProps) {
  return (
    <motion.div
      className="bg-gradient-to-br from-purple-950/40 to-black/60 backdrop-blur-sm border border-purple-500/30 rounded-lg p-6"
      initial={{ opacity: 0, y: 20 }}
      animate={{ opacity: 1, y: 0 }}
      transition={{ duration: 0.5 }}
      whileHover={{ scale: 1.02, borderColor: 'rgba(168, 85, 247, 0.5)' }}
    >
      <h3 className="text-purple-400 text-sm mb-2 uppercase tracking-wider">
        {title}
      </h3>
      <div className="flex items-baseline gap-2 mb-2">
        <motion.span
          className="text-4xl font-bold text-purple-200"
          key={value}
          initial={{ scale: 1.2, color: 'rgb(233, 213, 255)' }}
          animate={{ scale: 1, color: 'rgb(233, 213, 255)' }}
          transition={{ duration: 0.3 }}
        >
          {value}
        </motion.span>
        <span className="text-xl text-purple-400/70">{unit}</span>
      </div>
      <p className="text-purple-300/50 text-sm">{subtitle}</p>
    </motion.div>
  );
}
