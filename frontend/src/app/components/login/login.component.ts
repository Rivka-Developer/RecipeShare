import { Component } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';
import { Router, RouterModule } from '@angular/router';
import { ApiService } from '../../services/api.service';

@Component({
  selector: 'app-login',
  standalone: true,
  imports: [CommonModule, FormsModule, RouterModule],
  templateUrl: './login.component.html'
})
export class LoginComponent {
  credentials = { email: '', password: '' };

  constructor(private api: ApiService, private router: Router) {}

  login() {
    this.api.login(this.credentials).subscribe({
      next: (res: any) => {
        // ✅ שמירת ה-Token וה-User
        localStorage.setItem('access_token', res.access_token);  // ← חשוב!
        localStorage.setItem('user', JSON.stringify({
          user_id: res.user_id,
          username: res.username,
          role: res.role
        }));
        
        // עדכון ה-Service
        this.api.currentUser = {
          user_id: res.user_id,
          username: res.username,
          role: res.role
        };
        
        this.router.navigate(['/']);
      },
      error: (err) => {
        alert(err.error?.message || 'שגיאת התחברות');
      }
    });
  }
}