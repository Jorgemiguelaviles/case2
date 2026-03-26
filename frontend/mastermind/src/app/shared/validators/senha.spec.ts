import { strongPasswordValidator } from './senha';
import { FormControl } from '@angular/forms';

describe('strongPasswordValidator', () => {
  const validator = strongPasswordValidator();

  it('should return null for a valid strong password', () => {
    const control = new FormControl('Aa1!aaaa');
    const result = validator(control);
    expect(result).toBeNull();
  });

  it('should return error if missing uppercase', () => {
    const control = new FormControl('aa1!aaaa');
    const result = validator(control);
    expect(result).toEqual(jasmine.objectContaining({
      strongPassword: jasmine.objectContaining({ hasUpperCase: false })
    }));
  });

  it('should return error if missing lowercase', () => {
    const control = new FormControl('AA1!AAAA');
    const result = validator(control);
    expect(result).toEqual(jasmine.objectContaining({
      strongPassword: jasmine.objectContaining({ hasLowerCase: false })
    }));
  });

  it('should return error if missing number', () => {
    const control = new FormControl('Aa!aaaaa');
    const result = validator(control);
    expect(result).toEqual(jasmine.objectContaining({
      strongPassword: jasmine.objectContaining({ hasNumber: false })
    }));
  });

  it('should return error if missing special character', () => {
    const control = new FormControl('Aa1aaaaa');
    const result = validator(control);
    expect(result).toEqual(jasmine.objectContaining({
      strongPassword: jasmine.objectContaining({ hasSpecialChar: false })
    }));
  });

  it('should return error if length < 8', () => {
    const control = new FormControl('Aa1!aa');
    const result = validator(control);
    expect(result).toEqual(jasmine.objectContaining({
      strongPassword: jasmine.objectContaining({ hasMinLength: false })
    }));
  });

  it('should return error if contains spaces', () => {
    const control = new FormControl('Aa1! aaaa');
    const result = validator(control);
    expect(result).toEqual(jasmine.objectContaining({
      strongPassword: jasmine.objectContaining({ hasNoSpaces: false })
    }));
  });

  it('should return null for empty string', () => {
    const control = new FormControl('');
    const result = validator(control);
    expect(result).toBeNull();
  });
});