import { motion } from 'motion/react';
import { ArrowRight } from 'lucide-react';
import { useRef } from 'react';

interface InputPanelProps {
  value: string;
  onChange: (value: string) => void;
  onSubmit: (value: string) => void;
}

export function InputPanel({ value, onChange, onSubmit }: InputPanelProps) {
  const inputRef = useRef<HTMLInputElement>(null);

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault();
    onSubmit(value);
    inputRef.current?.blur();
  };

  return (
    <motion.div
      className="bg-gradient-to-br from-purple-950/40 to-black/60 backdrop-blur-sm border border-purple-500/30 rounded-lg p-6"
      initial={{ opacity: 0, y: 20 }}
      animate={{ opacity: 1, y: 0 }}
      transition={{ duration: 0.5, delay: 0.2 }}
    >
      <h3 className="text-purple-400 text-sm mb-4 uppercase tracking-wider">
        Input
      </h3>
      <form onSubmit={handleSubmit} className="flex gap-2">
        <input
          ref={inputRef}
          type="text"
          value={value}
          onChange={(e) => onChange(e.target.value)}
          placeholder="Enter value..."
          className="flex-1 bg-black/40 border border-purple-500/30 rounded px-4 py-2 text-purple-200 placeholder-purple-400/30 focus:outline-none focus:border-purple-400/50 transition-colors"
        />
        <motion.button
          type="submit"
          className="bg-purple-600/30 border border-purple-500/50 rounded px-4 py-2 text-purple-200 hover:bg-purple-600/50 transition-colors flex items-center gap-2"
          whileHover={{ scale: 1.05 }}
          whileTap={{ scale: 0.95 }}
        >
          <ArrowRight className="w-4 h-4" />
        </motion.button>
      </form>
    </motion.div>
  );
}