import { Component } from '@angular/core';
import { CommonModule } from '@angular/common';
import { RouterModule, Router } from '@angular/router'; // הייבוא החשוב ביותר!
import { ApiService } from '../../services/api.service';

@Component({
  selector: 'app-navbar',
  standalone: true,
  // ודאי ש-RouterModule רשום כאן ב-imports
  imports: [CommonModule, RouterModule], 
  templateUrl: './navbar.component.html',
  styleUrls: ['./navbar.component.css']
})
export class NavbarComponent {
  constructor(public api: ApiService, private router: Router) {}

  logout() {
    this.api.logout().subscribe({
      next: () => {
        localStorage.removeItem('user');
        this.api.currentUser = null;
        this.router.navigate(['/login']);
      },
      error: () => {
        localStorage.removeItem('user');
        this.api.currentUser = null;
        this.router.navigate(['/login']);
      }
    });
  }
}