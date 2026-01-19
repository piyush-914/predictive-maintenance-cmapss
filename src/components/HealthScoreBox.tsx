import { motion } from 'motion/react';

interface HealthScoreBoxProps {
  score: number;
}

export function HealthScoreBox({ score }: HealthScoreBoxProps) {
  const getHealthStatus = (score: number) => {
    if (score >= 80) return { color: 'green', label: 'Good', bgColor: 'bg-green-500' };
    if (score >= 50) return { color: 'yellow', label: 'Warning', bgColor: 'bg-yellow-500' };
    return { color: 'red', label: 'Critical', bgColor: 'bg-red-500' };
  };

  const status = getHealthStatus(score);

  return (
    <motion.div
      className="bg-gradient-to-br from-purple-950/40 to-black/60 backdrop-blur-sm border border-purple-500/30 rounded-lg p-6"
      initial={{ opacity: 0, y: 20 }}
      animate={{ opacity: 1, y: 0 }}
      transition={{ duration: 0.5 }}
      whileHover={{ scale: 1.02, borderColor: 'rgba(168, 85, 247, 0.5)' }}
    >
      <h3 className="text-purple-400 text-sm mb-2 uppercase tracking-wider">
        Health Score
      </h3>
      <div className="flex items-center gap-4 mb-2">
        <motion.span
          className="text-4xl font-bold text-purple-200"
          key={score}
          initial={{ scale: 1.2, color: 'rgb(233, 213, 255)' }}
          animate={{ scale: 1, color: 'rgb(233, 213, 255)' }}
          transition={{ duration: 0.3 }}
        >
          {score.toFixed(1)}
        </motion.span>
        <div className="flex items-center gap-2">
          <motion.div
            className={`w-3 h-3 rounded-full ${status.bgColor}`}
            animate={{ boxShadow: [`0 0 0px ${status.color}`, `0 0 12px ${status.color}`, `0 0 0px ${status.color}`] }}
            transition={{ duration: 2, repeat: Infinity }}
          />
          <span className="text-sm text-purple-300/70">{status.label}</span>
        </div>
      </div>
      <p className="text-purple-300/50 text-sm">System health indicator</p>
    </motion.div>
  );
}
