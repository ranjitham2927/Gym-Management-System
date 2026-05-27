import { useState } from 'react';
import { Plus, UserPlus, RefreshCw, Star, X } from 'lucide-react';
import { cn } from '@/lib/utils';
import { useNavigate } from 'react-router-dom';

const fabActions = [
  { icon: UserPlus, label: 'Enroll Member', path: '/members?action=add', color: 'bg-info' },
  { icon: RefreshCw, label: 'Renew Membership', path: '/members?action=renew', color: 'bg-success' },
  { icon: Star, label: 'Add Elite', path: '/leads?action=elite', color: 'bg-warning' },
];

export const FAB = () => {
  const [isOpen, setIsOpen] = useState(false);
  const navigate = useNavigate();

  const handleAction = (path: string) => {
    navigate(path);
    setIsOpen(false);
  };

  return (
    <div className="fixed bottom-6 right-6 z-50">
      {/* Action buttons */}
      <div className={cn(
        "absolute bottom-16 right-0 flex flex-col gap-3 transition-all duration-300",
        isOpen ? "opacity-100 translate-y-0" : "opacity-0 translate-y-4 pointer-events-none"
      )}>
        {fabActions.map((action, index) => (
          <button
            key={action.label}
            onClick={() => handleAction(action.path)}
            className={cn(
              "flex items-center gap-3 px-4 py-3 rounded-full shadow-lg transition-all duration-200 hover:scale-105",
              action.color,
              "text-white"
            )}
            style={{ 
              animationDelay: `${index * 50}ms`,
              transitionDelay: isOpen ? `${index * 50}ms` : '0ms'
            }}
          >
            <action.icon className="h-5 w-5" />
            <span className="font-medium whitespace-nowrap pr-2">{action.label}</span>
          </button>
        ))}
      </div>

      {/* Main FAB button */}
      <button
        onClick={() => setIsOpen(!isOpen)}
        className={cn(
          "relative flex h-14 w-14 items-center justify-center rounded-full shadow-lg transition-all duration-300 hover:scale-110",
          "gradient-primary text-primary-foreground",
          isOpen && "rotate-45"
        )}
      >
        {isOpen ? <X className="h-6 w-6" /> : <Plus className="h-6 w-6" />}
        {!isOpen && (
          <span className="absolute inset-0 rounded-full animate-ping bg-primary/30" />
        )}
      </button>
    </div>
  );
};
