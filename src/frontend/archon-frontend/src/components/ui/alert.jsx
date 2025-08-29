import React from 'react'

export function Alert({ className = '', children, ...props }) {
  return (
    <div 
      className={`relative w-full rounded-lg border p-4 [&>svg~*]:pl-7 [&>svg+div]:translate-y-[-3px] [&>svg]:absolute [&>svg]:left-4 [&>svg]:top-4 [&>svg]:text-foreground border-slate-200 ${className}`}
      {...props}
    >
      {children}
    </div>
  )
}

export function AlertDescription({ className = '', children, ...props }) {
  return (
    <div className={`text-sm [&_p]:leading-relaxed ${className}`} {...props}>
      {children}
    </div>
  )
}